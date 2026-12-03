-- 6) Знайти тренажери, які використовуються у вправах з індивідуальних програм, 
-- у яких кількість повторів перевищує середню кількість повторів по всіх вправах.

SELECT DISTINCT em.name
FROM task2.exercise_machines em
JOIN task2.program_details pd ON em.id = pd.exercise_machines_id
JOIN task2.program p ON pd.program_id = p.id
WHERE p.is_individual = true
  AND pd.repetitions > (SELECT AVG(repetitions) FROM task2.program_details);
