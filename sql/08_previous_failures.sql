SELECT failures AS previous_failures, COUNT(*) AS records,
 ROUND(AVG(G3),2) AS mean_grade, ROUND(100.0*AVG(passed),2) AS pass_percent
FROM filtered GROUP BY failures ORDER BY failures;
