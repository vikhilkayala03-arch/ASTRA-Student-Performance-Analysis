SELECT subject, COUNT(*) AS records, ROUND(AVG(G3),2) AS mean_grade,
 SUM(passed) AS passed_records, ROUND(100.0*AVG(passed),2) AS pass_percent,
 ROUND(AVG(absences),2) AS mean_absences
FROM filtered GROUP BY subject ORDER BY subject;
