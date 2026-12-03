-- 1) Вивести назви послуг, які 
-- доступні у спортзалі у вівторок і коштують менше 400 грн.

SELECT *
FROM task2.services
WHERE price < 400
AND EXISTS (SELECT 1 FROM task2.business_hours WHERE day = 'Вівторок');
