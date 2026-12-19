# Methodology and data dictionary

## Objectives

Analyze final marks, subject performance, pass percentages and recorded absences. Provide an understandable web interface that retrieves data from SQLite and displays six Matplotlib/Seaborn charts. Preserve evidence from raw data through the executed analyses.

## Provenance

Cortez, P. (2008), Student Performance [Dataset], UCI Machine Learning Repository, https://doi.org/10.24432/C5TG7T. The original study is Cortez, P. and Silva, A. (2008), *Using Data Mining to Predict Secondary School Student Performance*. The data combines school reports and questionnaires from two Portuguese secondary schools. Files were retrieved on 18 December 2026 from https://archive.ics.uci.edu/static/public/320/student+performance.zip.

UCI's catalog lists 649 instances. The archive has two course files: Mathematics with 395 rows and Portuguese with 649. Concatenating the courses gives 1,044 course records, not 1,044 independent people. The original documentation notes 382 students appear in both files. This project intentionally avoids demographic identity matching.

## Preprocessing policy and actual audit

1. Parse the original semicolon-delimited files separately. Keep their 33 source fields unchanged on disk.
2. Trim text, normalize school/sex codes to uppercase and yes/no analytical flags to lowercase. Treat empty strings and `?` as missing.
3. Check exact duplicates over the complete normalized source row within each course. Remove exact duplicate rows only. Do not merge similar demographic profiles or match courses.
4. Convert numeric analytical fields using explicit coercion. Reject rows missing valid school, G1/G2/G3 or absences. Grade fields must be integers from 0 to 20. Absences must be integer counts from 0 to 93. Never impute the outcome or measured absences.
5. For optional age, studytime and failures, replace invalid/missing values using the within-course median rounded to an integer. Fallback defaults of 17, 2 and 0 apply only when an entire optional field is missing. Record every imputation. Unknown sex/internet/activities categories remain explicit unknowns and encode as −1.
6. Select 11 source features plus source-row lineage. Omit other demographic, family and alcohol-use fields from the analytical table because the dashboard does not use them. Their originals remain available in `data/raw/`.
7. Calculate the subject-specific upper absence fence Q3 + 1.5 × IQR. Flag values above the fence and retain them. Range validation distinguishes invalid values from legitimate statistical extremes. Keep valid G3 = 0 outcomes.
8. Add a course-row ID, subject, pass flag, final percentage of maximum marks, grade change and four absence bands. Add binary category encodings. Store validated records under explicit SQLite constraints and indexes.
9. Run all eight SQL queries, save their output, render six full-population figures and record source file SHA-256 checksums. Validate SQLite integrity.

| Audit | Mathematics | Portuguese |
|---|---:|---:|
| Raw rows | 395 | 649 |
| Missing source cells | 0 | 0 |
| Exact duplicates removed | 0 | 0 |
| Rejected critical rows | 0 | 0 |
| Optional values imputed | 0 | 0 |
| Upper absence IQR fence | 20 | 15 |
| Flagged absence outliers retained | 15 | 21 |
| Zero final marks retained | 38 | 15 |
| Cleaned rows | 395 | 649 |

The supplied data needs no actual imputation or duplicate removal. The implemented policies still handle those cases, with deliberately modified test fixtures isolated from the real analytical dataset. Test fixtures are not part of the analysis.

## Analytical table

| Field | Meaning / encoding |
|---|---|
| record_id | MAT-0001 or POR-0001, course-specific source row ID |
| subject | Mathematics or Portuguese |
| source_row | 1-based data row in the original course file, excluding header |
| school | GP = Gabriel Pereira, MS = Mousinho da Silveira |
| sex | F / M as recorded, Unknown if invalid/missing |
| age | Integer years, 15–22 |
| studytime | 1: <2 hours/week, 2: 2–5, 3: 5–10, 4: >10 |
| failures | Recorded code for previous failures, preserved as supplied (0–4) |
| absences | Recorded count, 0–93 allowed by source documentation |
| G1 / G2 / G3 | First-period / second-period / final mark, 0–20 |
| internet / activities | yes / no / unknown source flags |
| passed | 1 when G3 ≥ 10, otherwise 0 |
| final_percent | G3 / 20 × 100, a percentage of maximum marks |
| grade_change | G3 − G1 in grade points |
| absence_band | 0, 1–5, 6–10, 11+ absences |
| absence_outlier | 1 above the course-specific upper IQR fence |
| sex_encoded | F=0, M=1, Unknown=−1, not an ordinal ranking |
| school_ms | GP=0, MS=1 |
| internet_encoded / activities_encoded | no=0, yes=1, unknown=−1 |

## Architecture

The browser loads local HTML/CSS/JavaScript. Flask validates filters against fixed enumerations. SQL uses `?` parameters for values, and column names come only from fixed application code. SQLite connections are read-only at runtime. Summary cards, the course roster and SQL results read the same filtered selection. A filtered dataframe supplies server-side Matplotlib/Seaborn rendering.

The chart cache includes the database modification timestamp and filter tuple. Matplotlib rendering uses the Agg backend and a lock to protect shared state across Waitress threads. There is no frontend build step, external font download, remote chart API or arbitrary SQL execution endpoint.

## SQL analyses

1. Subject aggregates: row count, mean mark, passed records, pass percentage and mean absences.
2. Absence-band groups: population, mean final mark and pass percentage.
3. School and subject comparison, including group sizes.
4. Weekly study-time codes and outcomes.
5. Support-review example: up to 20 records with G3 < 10 and absences > 10, ordered by lower marks then higher absences. The full matching count appears in the API summary.
6. G1/G2/G3 means and average grade change by subject.
7. Ten top course records with absence counts, using deterministic tie breaks.
8. Previous failure codes and final outcomes.

Numbered SQL files select from `filtered`, a CTE created by the backend. `reports/sql_results.json` contains the complete executed statement, bound parameters, column names and rows for each query. `run_queries.py` produces the same evidence at the command line.

## Charts and interpretation

- Subject boxplot: median, interquartile range and extremes in G3.
- Pass percentage bars: G3 ≥ 10 divided by course records in each subject.
- Absence scatter: raw absence counts against G3 with pass reference line.
- Grade histogram: count at each integer final mark, separated by subject.
- Grade progression: subject mean G1, G2 and G3 for the same selected course rows.
- Correlation heatmap: Pearson r for grades, absences, studytime code and failures. Ordinal-code correlations are descriptive approximations. Blank cells indicate undefined correlation for constant variables.

No predictive model is trained. Final grades are known outcomes, so the support shortlist is retrospective. Across-course overlap, different subject populations, unobserved factors and the historical two-school sample limit inference. Changing a filter changes the population and its correlations. Empty selections produce null averages, an empty table and a clear chart message. Absence counts cannot produce measured attendance percentages without scheduled-class totals.
