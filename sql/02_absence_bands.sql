SELECT absence_band, COUNT(*) AS records, ROUND(AVG(G3),2) AS mean_grade,
 ROUND(100.0*AVG(passed),2) AS pass_percent
FROM filtered GROUP BY absence_band
ORDER BY CASE absence_band WHEN '0' THEN 0 WHEN '1-5' THEN 1 WHEN '6-10' THEN 2 ELSE 3 END;
