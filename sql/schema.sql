-- Rebuild only the derived table. Raw source CSVs are never overwritten.
DROP TABLE IF EXISTS course_records;
CREATE TABLE course_records (
 school TEXT NOT NULL CHECK(school IN ('GP','MS')),
 sex TEXT NOT NULL CHECK(sex IN ('F','M','Unknown')),
 age INTEGER NOT NULL CHECK(age BETWEEN 15 AND 22),
 studytime INTEGER NOT NULL CHECK(studytime BETWEEN 1 AND 4),
 failures INTEGER NOT NULL CHECK(failures BETWEEN 0 AND 4),
 absences INTEGER NOT NULL CHECK(absences BETWEEN 0 AND 93),
 G1 INTEGER NOT NULL CHECK(G1 BETWEEN 0 AND 20),
 G2 INTEGER NOT NULL CHECK(G2 BETWEEN 0 AND 20),
 G3 INTEGER NOT NULL CHECK(G3 BETWEEN 0 AND 20),
 internet TEXT NOT NULL, activities TEXT NOT NULL,
 source_row INTEGER NOT NULL,
 absence_outlier INTEGER NOT NULL CHECK(absence_outlier IN (0,1)),
 subject TEXT NOT NULL CHECK(subject IN ('Mathematics','Portuguese')),
 record_id TEXT PRIMARY KEY,
 passed INTEGER NOT NULL CHECK(passed = (G3 >= 10)),
 final_percent REAL NOT NULL CHECK(final_percent = G3 * 5),
 grade_change INTEGER NOT NULL CHECK(grade_change = G3 - G1),
 absence_band TEXT NOT NULL CHECK(absence_band IN ('0','1-5','6-10','11+')),
 sex_encoded INTEGER NOT NULL, school_ms INTEGER NOT NULL,
 internet_encoded INTEGER NOT NULL, activities_encoded INTEGER NOT NULL
);
CREATE INDEX idx_subject_school ON course_records(subject, school);
CREATE INDEX idx_outcomes ON course_records(passed, absences);
