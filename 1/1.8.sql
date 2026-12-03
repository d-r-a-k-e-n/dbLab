-- 8. БД «Комп. фірма». Для кожного виробника знайдіть середній розмір екрану 
-- для ноутбуків, що ним випускається. Вивести: maker, середній розмір екрану. 
-- (Підказка: використовувати підзапити в якості обчислювальних стовпців)

SELECT DISTINCT maker,
(
    SELECT AVG(screen) 
    FROM Laptop l 
    JOIN Product p2 ON l.model = p2.model 
    WHERE p2.maker = p1.maker
) as avg_screen
FROM Product p1
WHERE type = 'Laptop';
