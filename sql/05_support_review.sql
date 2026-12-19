-- Retrospective descriptive shortlist, not a prediction or automated decision.
SELECT record_id,subject,school,G3,absences,grade_change
FROM filtered WHERE G3 < 10 AND absences > 10
ORDER BY G3 ASC,absences DESC,record_id LIMIT 20;
