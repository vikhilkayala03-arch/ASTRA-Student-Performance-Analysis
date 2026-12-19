"""Reproducible UCI CSV -> validated features -> SQLite pipeline. No synthetic data."""
from pathlib import Path
import argparse
import hashlib
import json
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parent
SUBJECTS = {'student-mat.csv': 'Mathematics', 'student-por.csv': 'Portuguese'}
REQUIRED = ['school', 'sex', 'age', 'studytime', 'failures', 'absences', 'G1', 'G2', 'G3', 'internet', 'activities']
NUMERIC = ['age', 'studytime', 'failures', 'absences', 'G1', 'G2', 'G3']


def clean_frame(raw, subject):
    """Normalize a complete course file, audit all changes, retain legitimate extremes."""
    missing_columns = set(REQUIRED) - set(raw.columns)
    if missing_columns:
        raise ValueError(f'Missing columns: {sorted(missing_columns)}')
    frame = raw.copy()
    audit = {'input_rows': len(frame), 'missing_cells_before': int(frame.isna().sum().sum())}
    changes = 0
    for col in frame.select_dtypes(include=['object', 'string']).columns:
        old = frame[col].copy()
        frame[col] = frame[col].map(lambda v: v.strip() if isinstance(v, str) else v)
        frame[col] = frame[col].replace({'': None, '?': None})
        if col in ['school', 'sex', 'address', 'Pstatus']:
            frame[col] = frame[col].str.upper()
        elif col in ['internet', 'activities']:
            frame[col] = frame[col].str.lower()
        changes += int((old.fillna('<NA>') != frame[col].fillna('<NA>')).sum())
    audit['normalized_cells'] = changes
    # Only complete source-row duplicates, within a subject, are eligible for removal.
    # Similar demographic profiles and cross-course records are never merged.
    audit['exact_duplicates_removed'] = int(frame.duplicated().sum())
    frame = frame.drop_duplicates().copy()
    frame['source_row'] = frame.index + 1
    for col in NUMERIC:
        frame[col] = pd.to_numeric(frame[col], errors='coerce')
    valid = frame.school.isin(['GP', 'MS'])
    for col, low, high in [('G1', 0, 20), ('G2', 0, 20), ('G3', 0, 20), ('absences', 0, 93)]:
        valid &= frame[col].between(low, high) & frame[col].mod(1).eq(0)
    audit['invalid_or_missing_critical_rows_removed'] = int((~valid).sum())
    frame = frame.loc[valid].copy()
    if frame.empty:
        raise ValueError('No valid course records remain')
    audit['imputed_cells'] = {}
    for col, low, high in [('age', 15, 22), ('studytime', 1, 4), ('failures', 0, 4)]:
        invalid = ~frame[col].between(low, high) | ~frame[col].mod(1).eq(0)
        frame.loc[invalid, col] = float('nan')
        audit['imputed_cells'][col] = int(frame[col].isna().sum())
        fallback = {'age': 17, 'studytime': 2, 'failures': 0}[col]
        median = frame[col].median() if frame[col].notna().any() else fallback
        frame[col] = frame[col].fillna(round(median))
    frame['sex'] = frame.sex.where(frame.sex.isin(['F', 'M']), 'Unknown')
    for col in ['internet', 'activities']:
        frame[col] = frame[col].where(frame[col].isin(['yes', 'no']), 'unknown')
    # Purpose-limited feature selection. Original 33-column records stay in data/raw.
    frame = frame[REQUIRED + ['source_row']].copy()
    for col in NUMERIC + ['source_row']:
        frame[col] = frame[col].astype(int)
    q1, q3 = frame.absences.quantile([.25, .75])
    upper = float(q3 + 1.5 * (q3 - q1))
    frame['absence_outlier'] = (frame.absences > upper).astype(int)
    frame['subject'] = subject
    prefix = 'MAT' if subject == 'Mathematics' else 'POR'
    frame['record_id'] = [f'{prefix}-{n:04d}' for n in frame.source_row]
    frame['passed'] = (frame.G3 >= 10).astype(int)
    frame['final_percent'] = frame.G3 * 5.0
    frame['grade_change'] = frame.G3 - frame.G1
    frame['absence_band'] = pd.cut(frame.absences, [-1, 0, 5, 10, 93], labels=['0', '1-5', '6-10', '11+']).astype(str)
    frame['sex_encoded'] = frame.sex.map({'F': 0, 'M': 1, 'Unknown': -1})
    frame['school_ms'] = (frame.school == 'MS').astype(int)
    for col in ['internet', 'activities']:
        frame[f'{col}_encoded'] = frame[col].map({'no': 0, 'yes': 1, 'unknown': -1})
    audit.update({'output_rows': len(frame), 'missing_cells_after': int(frame.isna().sum().sum()),
                  'absence_iqr_upper_fence': upper, 'absence_outliers_retained': int(frame.absence_outlier.sum()),
                  'zero_final_grades_retained': int(frame.G3.eq(0).sum())})
    return frame, audit


def build(root=ROOT):
    root = Path(root)
    (root / 'reports').mkdir(exist_ok=True)
    audits, frames, hashes = {}, [], {}
    for filename, subject in SUBJECTS.items():
        path = root / 'data/raw' / filename
        hashes[filename] = hashlib.sha256(path.read_bytes()).hexdigest()
        raw = pd.read_csv(path, sep=';')
        frame, audits[subject] = clean_frame(raw, subject)
        frames.append(frame)
    clean = pd.concat(frames, ignore_index=True)
    clean.to_csv(root / 'data/cleaned_records.csv', index=False)
    db_path = root / 'data/student_performance.db'
    with sqlite3.connect(db_path) as db:
        db.executescript((root / 'sql/schema.sql').read_text(encoding='utf-8'))
        clean.to_sql('course_records', db, if_exists='append', index=False)
        check = db.execute('PRAGMA integrity_check').fetchone()[0]
        assert check == 'ok', check
    report = {'source': 'https://archive.ics.uci.edu/dataset/320/student+performance',
              'download_url': 'https://archive.ics.uci.edu/static/public/320/student+performance.zip',
              'retrieved_date': '2026-12-18', 'license': 'CC BY 4.0', 'sha256': hashes,
              'analysis_unit': 'student-course record, not unique person', 'subjects': audits,
              'total_cleaned_records': len(clean), 'pass_threshold': 'G3 >= 10 out of 20',
              'attendance': 'Recorded absence counts. Total class days unavailable. No attendance percentage calculated.',
              'database_integrity': check}
    (root / 'reports/preprocessing_audit.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    # Execute the same eight SQL files exposed through the application.
    from analytics import execute_queries, write_static_charts
    results = execute_queries(db_path, {})
    (root / 'reports/sql_results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
    write_static_charts(db_path, root / 'reports/charts')
    print(json.dumps(report, indent=2))
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    build()
