# Presentation guide

Open `Student_Performance_Analysis.pptx` in PowerPoint or a compatible editor. The deck contains 13 slides, four editable native charts with embedded workbooks, three native tables, and speaker notes with source references. The orbital cover illustration consists of editable shapes.

1. Cover: system name, four team placeholders and date.
2. Objectives and overall course-record/pass totals.
3. Dataset, subject populations and attendance definition.
4. Architecture from source files to the browser.
5. Actual preprocessing audit and missing-value/encoding policy.
6. Database design and the eight executed SQL analyses.
7. Subject pass percentages and their different denominators.
8. Absence groups, grade means and weak pooled linear correlation.
9. Final-grade distribution including valid zero marks.
10. G1/G2/G3 progression by subject.
11. Functional interface, filtering and six chart types.
12. Tests, local verification and deployment status.
13. Outcomes and submission steps.

Replace the four cover placeholders with exactly four names. Add your roll numbers and college details if required. Update deployment status only after testing an actual public URL. The year 2026 follows the current request and should be checked against the class deadline.

Use **Edit Data** on each chart to inspect the embedded values and source notes. `chart_data.json` contains the calculated values used to build the four presentation exhibits. These charts summarize the same cleaned data used by the application. They are independent editable copies and do not automatically refresh when source CSVs change. Recompute and update the figures, text and notes together if you change the dataset or pass rule.

All slides were rendered and visually reviewed, and the PPTX package, layout, embedded chart ranges and workbook values passed structural checks. Desktop PowerPoint was not available for a native open/edit test. The website's animations are implemented in the application. The PowerPoint uses a consistent static visual theme for reliable editing and presentation.
