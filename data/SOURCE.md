# Dataset attribution and integrity

Cortez, P. (2008). Student Performance [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T.

- Catalog: https://archive.ics.uci.edu/dataset/320/student+performance
- Archive: https://archive.ics.uci.edu/static/public/320/student+performance.zip
- License: Creative Commons Attribution 4.0 International, https://creativecommons.org/licenses/by/4.0/
- Retrieved: 18 December 2026
- Original study: Cortez, P. and Silva, A. (2008), Using Data Mining to Predict Secondary School Student Performance.

`raw/student-mat.csv` (395 rows) and `raw/student-por.csv` (649 rows) are unmodified source files. Original `student.txt` and `student-merge.R` accompany them for provenance. No R runtime is needed by this application. The downloaded outer archive contained `student.zip`, from which these four files were read.

SHA-256:

```text
e47f9ee225e1ee6e69b7564e6dac7123e80b8486677fe111f351964cef5dec80  student-mat.csv
a7594a11d7771c0efe1a740824e0e833da9c4cad07c39a9766a874575563fb3f  student-por.csv
```

Adaptations: this project selects analytical features, validates and encodes them, creates row identifiers and derived outcome/band fields, and aggregates results. The generated cleaned CSV and database are adaptations of the attributed dataset. The code's MIT license does not replace the dataset's CC BY 4.0 license. No endorsement by the dataset author or UCI is implied.

The source does not include student names or explicit student identifiers. Course IDs are generated solely for this project. The original documentation records overlapping students between subjects, so the combined row count is not a unique-person count.
