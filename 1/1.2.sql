-- 2. БД «Кораблі». Знайти всі кораблі, імена класів яких закінчуються 
-- літерою 'o', але не на 'go'.

SELECT name
FROM Ships
WHERE class LIKE '%o' AND class NOT LIKE '%go';
