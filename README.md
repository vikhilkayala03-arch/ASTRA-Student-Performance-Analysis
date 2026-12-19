
# ✨ ASTRA
## Student Performance and Attendance Analysis System

<p align="center">

### Every Mark. Every Possibility.

**Academic Intelligence | Data Analytics | Interactive Dashboard**

A complete Foundations of Data Engineering (FDE) mini project featuring a responsive animated dashboard, Flask backend, SQLite database, reproducible data preprocessing, eight executed SQL analyses, and six Matplotlib/Seaborn visualizations.

</p>

---

## 🌐 Project Links

| Resource | Link |
|---|---|
| GitHub Repository | https://github.com/vikhilkayala03-arch/ASTRA-Student-Performance-Analysis |
| Local Application | http://127.0.0.1:8000 |
| Live Deployment | To be updated after deployment |
| Dataset Source | https://archive.ics.uci.edu/dataset/320/student+performance |
| Project Documentation | `docs/` |
| Presentation Slides | `presentation/` |

---

## 👥 1. Team Details

**Project Name:** ASTRA – Academic Intelligence

**Course:** Foundations of Data Engineering (FDE)

**Project Type:** Team Mini Project

**Team Size:** Exactly 4 Members

**Team Leader:** Vikhil

| S.No. | Team Member Name | PRN Number | Responsibility |
|---|---|---|---|
| 1 | Vikhil | 250200131 | Team Leader, Project Integration and Submission |
| 2 | Ramsai | 250200206 | Database Management and SQL Analysis |
| 3 | Akhil Eshwar | 250200369 | Data Analysis and Testing |
| 4 | Akhil | 250200451 | Visualization and Frontend Support |

**GitHub Repository Owner:** `vikhilkayala03-arch`

All four members collaborate through a common GitHub repository.

---

## 📌 2. Project Overview

ASTRA (Academic Intelligence) is a student performance and attendance analysis platform developed to understand academic performance, explore attendance patterns, compare subject-wise results and generate meaningful educational insights.

The system transforms raw student academic data into useful information through:

- Data collection and preprocessing.
- Data cleaning and validation.
- Exploratory data analysis.
- Interactive data visualizations.
- SQLite database management.
- SQL-based analytical queries.
- Flask backend development.
- Responsive web dashboard.

The project provides an integrated platform where users can explore student academic records, compare Mathematics and Portuguese performance, inspect grade distributions and understand absence patterns.

### Project Objectives

1. Collect relevant student academic performance data.
2. Handle missing values and duplicate records.
3. Identify and analyze outliers.
4. Perform categorical data encoding wherever required.
5. Create meaningful visualizations using Matplotlib and Seaborn.
6. Store cleaned data in an SQLite database.
7. Execute SQL queries to extract meaningful insights.
8. Develop a responsive frontend interface.
9. Develop a Flask backend to process requests and retrieve data.
10. Present the results through an interactive web application.

---

## 🎯 3. Problem Statement

Educational institutions generate large amounts of academic information, including student marks, examination results and attendance records.

However, raw datasets are difficult to understand without proper data preprocessing, analysis and visualization.

ASTRA addresses this problem by developing a data-driven academic intelligence system that processes student records, identifies performance trends and presents useful insights through an interactive dashboard.

---

## 🛠️ 4. Technologies Used

### Programming Language
- Python 3.12

### Frontend Technologies
- HTML5
- CSS3
- JavaScript

### Backend Technologies
- Flask
- Waitress

### Data Processing
- Pandas
- NumPy

### Data Visualization
- Matplotlib
- Seaborn

### Database
- SQLite
- SQL

### Development Tools
- Visual Studio Code
- Git
- GitHub
- Python Virtual Environment

### Deployment Technologies
- Docker
- Render configuration

---

## 📊 5. Dataset Description

**Dataset Name:** Student Performance Dataset

**Source:** UCI Machine Learning Repository

**Researcher:** Paulo Cortez (2008)

**DOI:** https://doi.org/10.24432/C5TG7T

**Original Dataset:**  
https://archive.ics.uci.edu/dataset/320/student+performance

**License:** Creative Commons Attribution 4.0 (CC BY 4.0)

### Dataset Information

| Attribute | Description |
|---|---|
| Dataset Type | Student Academic Performance |
| Subjects | Mathematics and Portuguese |
| Mathematics Records | 395 |
| Portuguese Records | 649 |
| Total Course Records | 1,044 |
| Grade Periods | G1, G2 and G3 |
| Maximum Grade | 20 |
| Minimum Grade | 0 |

### Important Dataset Columns

- G1 – First period grade.
- G2 – Second period grade.
- G3 – Final grade.
- Absences – Recorded student absences.
- Subject – Mathematics or Portuguese.
- School – School identification.

Each record represents one student-course record, not necessarily a unique individual.

---

## 🔄 6. Data Collection and Preprocessing

Data preprocessing is performed to improve the quality and reliability of the dataset.

### Preprocessing Steps

1. Collect the original dataset from UCI.
2. Load the dataset using Pandas.
3. Inspect the dataset structure and data types.
4. Identify missing values.
5. Detect and remove exact duplicate records.
6. Validate numerical grade ranges.
7. Normalize inconsistent text values.
8. Detect absence outliers using the IQR method.
9. Encode categorical variables wherever required.
10. Generate cleaned analytical features.
11. Store the cleaned dataset in SQLite.
12. Validate the processed dataset.

### Data Quality Audit

| Data Quality Check | Result |
|---|---:|
| Missing Cells | 0 |
| Exact Duplicate Records Removed | 0 |
| Absence Outliers Flagged | 36 |
| Absence Outliers Retained | Yes |

Valid extreme values are retained to avoid losing meaningful academic information.

### Important Data Interpretation

The original dataset does not provide scheduled class days. Therefore, the application does not calculate an attendance percentage.

Some students appear in both subject datasets. Their course records are analyzed separately, without claiming that all records represent different people.

---

## 📈 7. Data Visualizations

ASTRA includes six visualizations developed using Matplotlib and Seaborn.

### Visualization 1: Final Marks by Subject

- Compares Mathematics and Portuguese final marks.
- Shows median and grade distribution.
- Identifies extreme values.
- Uses a box plot.

### Visualization 2: Pass Percentage by Subject

- Compares subject-wise pass percentages.
- Identifies differences in academic outcomes.
- Uses a bar chart.

### Visualization 3: Absences and Final Marks

- Examines the relationship between absences and final marks.
- Helps identify academic performance patterns.
- Uses a scatter plot.

### Visualization 4: Distribution of Final Marks

- Displays the distribution of student grades.
- Helps understand grade frequency.
- Uses a histogram.

### Visualization 5: Additional Academic Performance Analysis

- Provides additional insights into academic performance.
- Supports subject-wise comparison.

### Visualization 6: Additional Attendance and Grade Analysis

- Provides additional insights into attendance and academic patterns.

All six visualizations are displayed through the ASTRA web interface rather than only inside Google Colab.

---

## 🗄️ 8. Database Management

ASTRA uses SQLite to store and retrieve cleaned academic records.

### Database Features

- Structured academic records.
- Subject-wise information.
- Grade information.
- Absence information.
- SQL-based analysis.
- Database-driven dashboard results.

### SQL Query Implementation

The project includes eight executed SQL analytical queries.

| Query No. | SQL Analysis |
|---|---|
| 01 | Subject Performance |
| 02 | Absence Bands |
| 03 | Schools and Subjects |
| 04 | Weekly Study Time |
| 05 | Support Review Shortlist |
| 06 | Grade Progression |
| 07 | Top Course Records |
| 08 | Previous Failures |

Each query extracts useful information from the cleaned dataset.

The SQL Explorer displays the query, bound parameters and executed results.

---

## 🖥️ 9. Web Application Features

### 1. Overview Dashboard

- Academic intelligence landing page.
- Project introduction.
- Dataset summary.
- Interactive filters.
- Key academic information.

### 2. Visual Analytics

- Six academic visualizations.
- Subject-wise performance comparison.
- Grade distribution.
- Attendance and marks analysis.
- Interactive filtering.

### 3. Course Records

- Course ID search.
- Student academic records.
- Subject information.
- School information.
- G1, G2 and G3 grades.
- Absence records.
- Pass/fail outcome.
- CSV download functionality.
- Pagination.

### 4. SQL Explorer

- Eight executed SQL queries.
- Query selection.
- SQL statement display.
- Executed results.
- Bound parameters.
- Database-driven insights.

### 5. Methodology

- Dataset source.
- Data preprocessing steps.
- Analysis methodology.
- Data quality audit.
- Research limitations.

### 6. User Interface

- Responsive dashboard.
- Modern dark-themed interface.
- Animated visual elements.
- Mobile navigation.
- Keyboard focus states.
- Reduced-motion support.
- Interactive filters.
- Empty and error states.

---

## 🏗️ 10. System Architecture

```text
             DATA SOURCE
                  |
                  v
          DATA COLLECTION
                  |
                  v
         DATA PREPROCESSING
                  |
                  v
          CLEANED DATASET
                  |
                  v
          SQLITE DATABASE
                  |
                  v
           FLASK BACKEND
                  |
           +------+------+
           |             |
           v             v
       SQL QUERIES    ANALYTICS
           |             |
           +------+------+
                  |
                  v
          WEB APPLICATION
                  |
           +------+------+
           |             |
           v             v
        DASHBOARD      CHARTS
           |
           v
       USER INSIGHTS
```

---

## 📂 11. Project Folder Structure

```text
Student_Performance_FDE/
│
├── data/
│   ├── raw/
│   ├── cleaned_records.csv
│   └── student_performance.db
│
├── docs/
│
├── presentation/
│
├── reports/
│   ├── verification.md
│   └── sql_results.json
│
├── sql/
│   ├── 01_subject_summary.sql
│   ├── 02_absence_bands.sql
│   ├── 03_school_comparison.sql
│   ├── 04_study_time.sql
│   ├── 05_support_review.sql
│   ├── 06_grade_progression.sql
│   ├── 07_top_records.sql
│   ├── 08_previous_failures.sql
│   └── schema.sql
│
├── static/
│   ├── app.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── tests/
│   └── test_system.py
│
├── app.py
├── analytics.py
├── preprocess.py
├── run_queries.py
├── download_data.py
├── requirements.txt
├── requirements-dev.txt
├── Dockerfile
├── render.yaml
├── START_HERE.txt
├── start_windows.bat
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 12. Installation and Execution

The application can run locally without internet access after installing all required Python dependencies.

The first installation requires internet access to download dependencies.

### Windows Installation

**Requirements:** Python 3.12.

#### Step 1: Clone the Repository

```powershell
git clone https://github.com/vikhilkayala03-arch/ASTRA-Student-Performance-Analysis.git
```

#### Step 2: Open the Project Folder

```powershell
cd ASTRA-Student-Performance-Analysis
```

#### Step 3: Create a Virtual Environment

```powershell
python -m venv .venv
```

#### Step 4: Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

#### Step 5: Start the Application

```powershell
.\start_windows.bat
```

Alternatively:

```powershell
.\.venv\Scripts\python.exe app.py
```

#### Step 6: Open the Dashboard

Visit:

http://127.0.0.1:8000

Keep the terminal open while using the application.

Press `Ctrl + C` to stop the server.

### macOS / Linux Installation

Create the virtual environment:

```bash
python3.12 -m venv .venv
```

Install dependencies:

```bash
.venv/bin/python -m pip install -r requirements-dev.txt
```

Run the application:

```bash
.venv/bin/python app.py
```

Open:

http://127.0.0.1:8000

---

## 🔍 13. Rebuild and Verify

Stop the application before rebuilding the dataset.

Use the virtual environment Python executable.

### Windows

```powershell
.\.venv\Scripts\python.exe preprocess.py
```

```powershell
.\.venv\Scripts\python.exe run_queries.py
```

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

### macOS / Linux

```bash
.venv/bin/python preprocess.py
```

```bash
.venv/bin/python run_queries.py
```

```bash
.venv/bin/python -m pytest -q
```

The preprocessing pipeline rebuilds the derived table, cleaned CSV, audit, SQL results and six chart images from the bundled raw CSV files.

Raw source data is not overwritten.

---

## 📊 14. Main Analytical Results

The following results are based on the executed project analysis.

| Measure | Mathematics | Portuguese |
|---|---:|---:|
| Course Records | 395 | 649 |
| Mean Final Grade | 10.42 | 11.91 |
| Passed Records | 265 | 549 |
| Pass Percentage | 67.09% | 84.59% |
| Mean Absences | 5.71 | 3.66 |

### Combined Results

| Metric | Result |
|---|---:|
| Total Course Records | 1,044 |
| Mean Final Grade | 11.34 |
| Total Passed Records | 814 |
| Overall Pass Percentage | 77.97% |
| Mean Absences | 4.43 |

### Key Findings

1. Portuguese has a higher observed pass percentage than Mathematics.
2. The pass-rate difference between the two subjects is 17.50 percentage points.
3. Mathematics and Portuguese show different final-grade distributions.
4. The pooled Pearson correlation between absences and final grades is approximately -0.046.
5. This indicates a weak linear association in the analyzed records.
6. The observed association does not establish that absences cause lower academic grades.

Valid zero grades and high absence counts remain in the analysis.

---

## ⚠️ 15. Limitations and Responsible Interpretation

- The dataset contains historical academic records from two Portuguese schools.
- It does not represent all educational institutions.
- Total scheduled class days are unavailable.
- Attendance percentages cannot be reliably calculated.
- Some students appear in both subject datasets.
- Academic results are observational.
- The support review shortlist is descriptive, not predictive.
- No automated educational decisions should be made using these results.
- Human review is necessary when interpreting student support needs.

---

## 🔮 16. Future Enhancements

Potential future improvements include:

- Advanced academic performance prediction.
- Interactive student-level analytics.
- Additional educational datasets.
- Improved filtering and reporting.
- Automated academic report generation.
- Cloud database integration.
- Enhanced dashboard features.
- Advanced educational analytics.

---

## 🤝 17. GitHub Team Collaboration

Repository:

https://github.com/vikhilkayala03-arch/ASTRA-Student-Performance-Analysis

All four members are invited as collaborators in the same repository.

### Collaboration Workflow

1. Clone the repository.
2. Create an individual feature branch.
3. Make the assigned changes.
4. Test the changes locally.
5. Commit the changes.
6. Push the feature branch.
7. Create a Pull Request.
8. Team leader reviews and merges the changes.

### Example Git Commands

```bash
git clone https://github.com/vikhilkayala03-arch/ASTRA-Student-Performance-Analysis.git
```

```bash
git checkout -b feature-name
```

```bash
git add .
git commit -m "Update project feature"
git push -u origin feature-name
```

The team leader manages integration and final submission.

---

## 🌍 18. Deployment

The project includes deployment configuration files:

- Dockerfile
- render.yaml

Deployment instructions are available in:

`docs/DEPLOYMENT.md`

A public deployment URL will be added after successful deployment and verification.

The local address `http://127.0.0.1:8000` is not a public URL.

Before submission, verify:

1. Public application accessibility.
2. Dashboard functionality.
3. Chart rendering.
4. Filters and search.
5. SQL query execution.
6. CSV downloads.
7. Health endpoint.
8. Database availability.

---

## 📦 19. Academic Submission Requirements

The final project submission includes:

### 1. Presentation Slides

Slides explaining:

- Project objectives.
- Dataset description.
- Data collection.
- Data preprocessing.
- Methodology.
- System architecture.
- SQL analysis.
- Visualizations.
- Key findings.
- Conclusion.

### 2. Complete Source Code ZIP

The ZIP includes:

- Frontend source code.
- Backend source code.
- Preprocessing scripts.
- Database files.
- SQL files.
- Requirements files.
- Tests.
- Documentation.
- Necessary project assets.

### 3. Working Deployment URL

The team leader submits the actual deployed project URL after testing.

**Submission Responsibility:** Team Leader – Vikhil.

---

## 🙏 20. Acknowledgements

We sincerely thank our faculty for providing the opportunity to develop this Foundations of Data Engineering mini project.

We acknowledge the UCI Machine Learning Repository and Paulo Cortez for providing the Student Performance dataset.

We also thank all four team members for their contributions to the development and completion of ASTRA.

---

## 📜 21. License

Project source code is licensed under the MIT License.

The Student Performance dataset is licensed under Creative Commons Attribution 4.0 (CC BY 4.0), with separate attribution.

Refer to:

- `LICENSE`
- `data/SOURCE.md`

Third-party Python packages retain their respective licenses.

---

<p align="center">

# ✨ ASTRA — ACADEMIC INTELLIGENCE

### Every Mark. Every Possibility.

**Developed by Team ASTRA**

Vikhil | Ramsai | Akhil Eshwar | Akhil

**Foundations of Data Engineering – Mini Project**

</p>
