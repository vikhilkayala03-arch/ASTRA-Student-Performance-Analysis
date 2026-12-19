# ASTRA
## Student Performance and Attendance Analysis System

A complete FDE mini project with a responsive animated dashboard, Flask backend, SQLite database, reproducible preprocessing, eight executed SQL analyses, and six Matplotlib/Seaborn charts. All data and browser assets are included. After installing Python dependencies, the application runs without an internet connection.

**Submission deadline:** 20 December 2026, using the year of the current request. Confirm your class deadline and replace the four team placeholders before submission.

### Start on Windows

Install **Python 3.12**, extract the ZIP, open the `Student_Performance_FDE` folder and double-click `start_windows.bat`. Then visit **http://127.0.0.1:8000**. The first run downloads Python dependencies and needs internet access. Keep the terminal open. Press Ctrl+C to stop.

Or run these commands in PowerShell from the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe app.py
```

No activation or PowerShell execution-policy change is required.

### Start on macOS / Linux

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python app.py
```

Open http://127.0.0.1:8000. `app.py` uses Waitress, with debug mode disabled. The prebuilt SQLite database is ready to use.

### What to explore

- Use subject, school, outcome and absence-band filters. Search a course ID such as `MAT-0001`. All filters affect the KPIs, charts, SQL analyses and CSV export.
- Compare marks and pass percentages, inspect absences, follow grade progression and explore correlations.
- Browse course records with pagination, download the filtered CSV, and inspect each executed SQL query with its bound parameters and result table.
- Pause animations using the sidebar control. Reduced-motion system settings are respected. Mobile navigation, keyboard focus states and empty/error states are included.

### Verified dataset and definitions

Source: Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. DOI: [10.24432/C5TG7T](https://doi.org/10.24432/C5TG7T). [Original source](https://archive.ics.uci.edu/dataset/320/student+performance), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retrieved 18 December 2026. The unmodified original files, source documentation and SHA-256 checksums are bundled.

| Measure | Definition |
|---|---|
| Analysis unit | One student-course record, not a unique person |
| Population | 395 Mathematics + 649 Portuguese = 1,044 course records |
| Grade periods | G1 first period, G2 second period, G3 final mark, each 0–20 |
| Pass rule | Project rule: G3 ≥ 10 / 20 |
| Pass percentage | 100 × passed course records / selected course records |
| Attendance measure | Recorded absence count per course record |
| Support review | Retrospective descriptive rule: G3 < 10 and absences > 10 |

**The source does not provide scheduled class days, so the system does not calculate an attendance percentage.** Some students took both subjects. Their course records remain separate and no unique-person total is claimed. G1/G2/G3 are assessment periods, not three subjects. This historical observational sample represents two Portuguese schools, not current students in your college. The support shortlist is a demonstration, not a prediction or automatic decision.

### Rebuild and verify

Stop the server before rebuilding. Use the Python executable from your virtual environment:

```powershell
.\.venv\Scripts\python.exe preprocess.py
.\.venv\Scripts\python.exe run_queries.py
.\.venv\Scripts\python.exe -m pytest -q
```

On macOS/Linux replace `.\.venv\Scripts\python.exe` with `.venv/bin/python`. The pipeline rebuilds the derived table, cleaned CSV, audit, executed SQL results and six PNG files from the bundled raw CSVs. It never overwrites the raw source data. Run it only on trusted local source files, with no active server. `download_data.py` optionally retrieves and checks the original source again.

`reports/verification.md` records the actual delivered checks and limitations. `reports/sql_results.json` contains the output of all eight SQL queries. To run a query manually in a SQLite browser, prefix it with `WITH filtered AS (SELECT * FROM course_records)` because each numbered SQL file targets the application's filtered CTE.

### Main results

| Subject | Course records | Mean G3 / 20 | Passed | Pass percentage | Mean absences |
|---|---:|---:|---:|---:|---:|
| Mathematics | 395 | 10.42 | 265 | 67.09% | 5.71 |
| Portuguese | 649 | 11.91 | 549 | 84.59% | 3.66 |
| Combined | 1,044 | 11.34 | 814 | 77.97% | 4.43 |

The 17.50 percentage-point pass-rate gap compares different course populations. The pooled Pearson correlation between absences and G3 is approximately −0.046, a weak linear association. It does not justify a claim that absences cause lower grades. Valid zero grades and high absence counts remain in the analysis.

### Project files

```text
app.py                      Flask routes and validated request filters
analytics.py                Parameterized SQL, aggregates and chart rendering
preprocess.py               Cleaning, encoding, auditing and database build
run_queries.py              Execute and print all eight SQL analyses
download_data.py            Optional source retrieval with checksum validation
templates/index.html        Accessible dashboard structure
static/style.css, app.js    Responsive design, particles, counters and interactions
data/raw/                   Original source CSVs and documentation
data/cleaned_records.csv    Validated analytical features
data/student_performance.db Ready-to-use SQLite database
sql/                        Schema and eight meaningful SQL queries
reports/                    Audit, query results, figures and verification
tests/test_system.py        Preprocessing, SQL, API, chart and export checks
docs/                       Methodology, deployment, demo and submission guide
presentation/               Editable PowerPoint presentation and slide sources
requirements*.txt           Application and test dependencies
Dockerfile, render.yaml     Deployment configuration
start_windows.bat           Windows launcher
```

### Team of exactly four

| Member | Name / roll number | Suggested responsibility |
|---|---|---|
| 1, team leader | [Member 1 Name] / [Roll No.] | Integration and submission |
| 2 | [Member 2 Name] / [Roll No.] | Data preprocessing and database |
| 3 | [Member 3 Name] / [Roll No.] | Frontend and visual design |
| 4 | [Member 4 Name] / [Roll No.] | Charts, testing and presentation |

Update the table and the presentation with your actual contributions. Register the same four members in the instructor's Google Sheet yourself. Only the team leader submits.

### Deployment

See `docs/DEPLOYMENT.md` for Render and Docker instructions. **No public deployment URL is claimed.** Local testing does not establish public availability. After deploying, check `/health`, every chart, filtering and CSV downloads before submitting the actual URL. A hosting account and repository are required for the Render workflow.

### Licensing

Project source code: MIT, see `LICENSE`. Dataset: CC BY 4.0 with separate attribution in `data/SOURCE.md`. Source adaptations include feature selection, validation, category encoding and derived analytical fields. Python packages retain their own licenses.
