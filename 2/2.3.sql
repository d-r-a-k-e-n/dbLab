-- 3) Для кожного тренера знайти кількість індивідуальних програм, які він веде.

SELECT t.full_name, COUNT(p.id) as individual_progs
FROM task2.trainers t
JOIN task2.program p ON t.id = p.trainer_id
WHERE p.is_individual = true
GROUP BY t.id, t.full_name;
