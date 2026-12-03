-- 5) Вивести імена клієнтів, їх індивідуального тренера та назву тренувальної 
-- програми, яку вони зараз проходять.

SELECT c.full_name AS client, t.full_name AS trainer, p.name AS program
FROM task2.customers c
JOIN task2.program p ON c.id = p.customer_id
JOIN task2.trainers t ON p.trainer_id = t.id;
