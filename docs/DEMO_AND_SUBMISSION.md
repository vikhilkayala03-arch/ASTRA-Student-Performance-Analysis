# Demonstration and submission guide

## Before 20 December

- Replace `[Member 1 Name]` through `[Member 4 Name]` and roll-number placeholders in the README and presentation. Use exactly four members and mark the team leader.
- Confirm the assigned project and register the team in the instructor's Google Sheet. The Google Sheet link was not supplied, so this administrative step remains with the team.
- Extract the ZIP into a clean folder. Install dependencies and launch the system using the README.
- Run `python -m pytest -q` in the project environment. Rebuild with `python preprocess.py` if you change the source files.
- If a working URL is required, deploy using `DEPLOYMENT.md` and verify the actual public service. Replace any URL placeholder in your submission with that verified URL.
- Only the team leader submits the slides, full source ZIP and the working URL where applicable. Confirm the actual portal cutoff time with the instructor.

## A six-minute presentation

1. Introduce the question: how do marks and recorded absences vary by subject and school?
2. Credit UCI and explain 1,044 course records, two subjects and two schools. Explain why attendance percentages are unavailable.
3. Walk through preprocessing: actual zero missing/duplicate records, validations, binary encoding and 36 retained absence outliers. Mention zero final grades remain valid.
4. Show the dashboard at full population. Explain 77.97% overall pass percentage and the different subject populations behind their pass-rate gap.
5. Filter Mathematics, then MS. Show how metrics and charts respond. Browse the SQL explorer and one filtered query's result. Search `MAT-0001`, export, then reset.
6. Explain the SQLite schema, read-only backend, six rendered figures and test evidence. Close with observational limitations and the actual deployment status.

## Suggested viva answers

**Why SQLite?** It is a local relational database with constraints, parameterized queries and no separate database-service setup, suitable for this small reproducible project.

**Why keep outliers?** An unusual absence count can be a legitimate source observation. We separate source-valid ranges from statistical IQR flags and do not discard evidence just to improve a chart.

**Where are the missing values handled if none exist?** The policy is implemented in `clean_frame`, audited on the source and tested with intentionally modified fixtures. We do not add missing values to the real dataset.

**Are these all different students?** No. Each row is a course enrolment. Some students took both courses. We do not infer identities from sensitive demographic combinations.

**Why no attendance percentage?** The source has absence counts but no total scheduled days or sessions. Calculating a percentage would require an unsupported denominator.

**Does the analysis prove attendance causes better marks?** No. The pooled linear correlation is weak and the data is observational. The dashboard reports associations and group differences without causal claims.

**Is there machine learning?** No. The assignment requires cleaning, SQL, visualizations and a functional interface. The support-review example uses an explicit retrospective rule, not a predictive model.

**How is SQL injection prevented?** Filters use fixed allowed values. Search strings use bound `?` parameters. Runtime database connections use SQLite read-only mode. The application does not accept arbitrary SQL.

**Which frontend libraries are needed?** None. Local HTML/CSS and JavaScript provide the visual interface, particles, counters and responsive layout. Matplotlib/Seaborn on the server provide the figures.

## Assignment traceability

| Requirement | Implementation / evidence |
|---|---|
| Real web dataset | UCI raw CSVs, source attribution and checksums |
| Missing/duplicate/inconsistent data | `preprocess.py`, audit, edge-case tests |
| Outliers and encoding | IQR flags retained, binary encodings, documented dictionary |
| At least four meaningful Matplotlib/Seaborn charts | Six chart functions, API PNG routes, visible dashboard panels |
| MySQL or SQLite | Bundled SQLite file and constrained schema |
| At least five executed SQL queries | Eight numbered SQL files and saved executed results |
| User-friendly frontend | Responsive animated HTML/CSS/JS dashboard |
| Processing and database backend | Flask, preprocessing, parameterized SQL and chart rendering |
| Slides | `presentation/Student_Performance_Analysis.pptx` |
| Complete source ZIP | All application, source data, DB, SQL, docs and tests included |
| Working URL where applicable | Deployment guide/config included, public deployment pending |
