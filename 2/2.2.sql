-- 2) Знайти середню кількість клієнтів, яких обслуговує кожен тренер.

SELECT AVG(clients_count) FROM (
	SELECT trainer_id, COUNT(DISTINCT customer_id) as clients_count 
    FROM task2.program GROUP BY trainer_id
) sub;
