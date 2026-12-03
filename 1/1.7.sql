-- 7. БД «Комп. фірма». Знайти тих виробників ПК, усі моделі ПК яких є в 
-- наявності в таблиці PC (використовувати засоби групової статистики). Вивести maker.

SELECT maker
FROM Product p
LEFT JOIN PC ON p.model = PC.model
WHERE p.type = 'PC'
GROUP BY maker
HAVING COUNT(DISTINCT p.model) = COUNT(DISTINCT PC.model);
