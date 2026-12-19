SELECT subject, ROUND(AVG(G1),2) AS period_1, ROUND(AVG(G2),2) AS period_2,
 ROUND(AVG(G3),2) AS final_grade, ROUND(AVG(grade_change),2) AS mean_change
FROM filtered GROUP BY subject ORDER BY subject;
