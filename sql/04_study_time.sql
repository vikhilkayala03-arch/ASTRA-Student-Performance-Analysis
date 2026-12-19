SELECT studytime AS studytime_code, COUNT(*) AS records, ROUND(AVG(G3),2) AS mean_grade,
 ROUND(100.0*AVG(passed),2) AS pass_percent
FROM filtered GROUP BY studytime ORDER BY studytime;
