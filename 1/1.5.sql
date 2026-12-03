-- 5. БД «Комп. фірма». Знайдіть виробників, які б випускали одночасно 
-- ПК та ноутбуки зі швидкістю 750 МГц та вище. Виведіть: maker.

SELECT maker
FROM Product p JOIN PC ON p.model = PC.model
WHERE PC.speed >= 750
INTERSECT
SELECT maker
FROM Product p JOIN Laptop l ON p.model = l.model
WHERE l.speed >= 750;
