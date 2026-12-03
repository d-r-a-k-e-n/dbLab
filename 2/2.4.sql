-- 4) і вивести лише тих тренерів, у яких понад 3 активних програм.

SELECT t.full_name, COUNT(p.id) as active_count
FROM task2.trainers t
JOIN task2.program p ON t.id = p.trainer_id
WHERE p.is_active = true
GROUP BY t.id, t.full_name
HAVING COUNT(p.id) > 3;
