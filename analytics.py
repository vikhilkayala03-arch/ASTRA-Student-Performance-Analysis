"""Read-only SQL analytics and server-rendered Matplotlib/Seaborn figures."""
from pathlib import Path
from contextlib import closing
from functools import lru_cache
from threading import Lock
import io
import sqlite3
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parent
CHARTS = {'subject': 'Final marks by subject', 'outcome': 'Pass percentage by subject',
          'attendance': 'Absences and final marks', 'distribution': 'Distribution of final marks',
          'progress': 'Grade progression', 'correlation': 'Academic correlations'}
LOCK = Lock()
COLORS = ['#53dfcf', '#9d94ff']
TITLES = ['Subject performance', 'Absence bands', 'Schools and subjects', 'Weekly study time',
          'Support review shortlist', 'Grade progression', 'Top course records', 'Previous failures']


def connect(path):
    db = sqlite3.connect(Path(path).resolve().as_uri() + '?mode=ro', uri=True)
    db.row_factory = sqlite3.Row
    return db


def where(filters):
    clauses, values = [], []
    for key in ['subject', 'school', 'passed', 'absence_band']:
        if filters.get(key) is not None:
            clauses.append(f'{key} = ?')
            values.append(filters[key])
    if filters.get('search'):
        clauses.append('record_id LIKE ?')
        # Search is literal text, not a SQL fragment.
        values.append('%' + filters['search'] + '%')
    return (' WHERE ' + ' AND '.join(clauses) if clauses else ''), values


def read_frame(path, filters):
    clause, values = where(filters)
    with closing(connect(path)) as db:
        return pd.read_sql_query('SELECT * FROM course_records' + clause, db, params=values)


def execute_queries(path, filters):
    clause, values = where(filters)
    prefix = 'WITH filtered AS (SELECT * FROM course_records' + clause + ')\n'
    results = []
    with closing(connect(path)) as db:
        for title, file in zip(TITLES, sorted((ROOT / 'sql').glob('[0-9]*.sql'))):
            sql = prefix + file.read_text(encoding='utf-8')
            cursor = db.execute(sql, values)
            results.append({'id': file.stem, 'title': title, 'sql': sql, 'parameters': values,
                            'columns': [d[0] for d in cursor.description],
                            'rows': [dict(row) for row in cursor.fetchall()]})
    return results


def summary(path, filters):
    clause, values = where(filters)
    with closing(connect(path)) as db:
        row = dict(db.execute('SELECT COUNT(*) AS records, AVG(G3) AS mean_grade, '
                   '100.0*AVG(passed) AS pass_percent, AVG(absences) AS mean_absences, '
                   'SUM(passed) AS passed_records, SUM(G3<10 AND absences>10) AS review_records '
                   'FROM course_records' + clause, values).fetchone())
    return {k: round(v, 2) if isinstance(v, float) else v for k, v in row.items()}


def chart_png(frame, name):
    if name not in CHARTS:
        raise ValueError('Unknown chart')
    # Matplotlib has shared global state. Serialize rendering across server threads.
    with LOCK, plt.rc_context({'figure.facecolor': '#101b2b', 'axes.facecolor': '#101b2b',
            'axes.edgecolor': '#344153', 'text.color': '#e9eff8', 'axes.labelcolor': '#b8c6d8',
            'xtick.color': '#b8c6d8', 'ytick.color': '#b8c6d8', 'grid.color': '#26354b',
            'font.size': 11, 'font.family': 'DejaVu Sans', 'axes.spines.top': False,
            'axes.spines.right': False}):
        fig, ax = plt.subplots(figsize=(8.6, 4.6), layout='constrained')
        if frame.empty:
            ax.text(.5, .5, 'No records match these filters', ha='center', transform=ax.transAxes)
            ax.set_axis_off()
        elif name == 'subject':
            sns.boxplot(data=frame, x='subject', y='G3', hue='subject', palette={'Mathematics': COLORS[0], 'Portuguese': COLORS[1]}, legend=False, ax=ax, width=.42)
            ax.set(xlabel='', ylabel='Final mark / 20', ylim=(-.5, 21))
        elif name == 'outcome':
            rates = frame.groupby('subject').passed.mean().mul(100)
            bars = ax.bar(rates.index, rates.values, color=COLORS[:len(rates)], width=.42)
            ax.bar_label(bars, fmt='%.1f%%', padding=8, color='#e9eff8')
            ax.set(ylabel='Pass percentage', ylim=(0, 112))
        elif name == 'attendance':
            for i, (subject, group) in enumerate(frame.groupby('subject')):
                ax.scatter(group.absences, group.G3, s=22, alpha=.45, label=subject, color=COLORS[i])
            ax.axhline(10, color='#f8c77b', linestyle='--', linewidth=1, label='Pass mark: 10')
            ax.set(xlabel='Recorded absences (count)', ylabel='Final mark / 20', ylim=(-.5, 21))
            ax.legend(frameon=False, fontsize=9)
        elif name == 'distribution':
            for i, (subject, group) in enumerate(frame.groupby('subject')):
                ax.hist(group.G3, bins=np.arange(-.5, 21.5), alpha=.6, label=subject, color=COLORS[i])
            ax.set(xlabel='Final mark / 20', ylabel='Course records', xlim=(-.5, 20.5))
            ax.legend(frameon=False)
        elif name == 'progress':
            means = frame.groupby('subject')[['G1', 'G2', 'G3']].mean()
            for i, (subject, row) in enumerate(means.iterrows()):
                ax.plot(['Period 1', 'Period 2', 'Final'], row.values, marker='o', color=COLORS[i], label=subject, linewidth=2.5)
                for x, y in enumerate(row.values):
                    ax.annotate(f'{y:.2f}', (x, y), xytext=(0, 10), textcoords='offset points', ha='center')
            ax.set(ylabel='Mean mark / 20', ylim=(0, 20))
            ax.legend(frameon=False)
        elif name == 'correlation':
            corr = frame[['G1', 'G2', 'G3', 'absences', 'studytime', 'failures']].corr()
            # Constant columns produce NaN, displayed as blank rather than a fabricated zero.
            sns.heatmap(corr, annot=True, fmt='.2f', vmin=-1, vmax=1, cmap='vlag', ax=ax, cbar_kws={'label': 'Pearson r'})
            ax.tick_params(axis='x', rotation=0)
        if not frame.empty and name != 'correlation':
            ax.grid(axis='y', alpha=.5)
            ax.set_axisbelow(True)
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=130)
        plt.close(fig)
        return buf.getvalue()


@lru_cache(maxsize=128)
def cached_chart(path, modified_ns, name, filter_items):
    return chart_png(read_frame(path, dict(filter_items)), name)


def write_static_charts(path, directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    frame = read_frame(path, {})
    for name in CHARTS:
        (directory / f'{name}.png').write_bytes(chart_png(frame, name))
