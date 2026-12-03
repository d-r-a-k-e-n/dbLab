-- 3. БД «Комп. фірма». Вкажіть виробника для тих ноутбуків, 
-- що мають жорсткий диск об’ємом не менше 10 Гбайт. Вивести: maker, type, speed, hd.

SELECT p.maker, p.type, l.speed, l.hd
FROM Product p
JOIN Laptop l ON p.model = l.model
WHERE l.hd >= 10;
