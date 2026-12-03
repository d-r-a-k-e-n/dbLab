-- 10. БД «Комп. фірма». Знайдіть середню ціну ПК та ноутбуків, що випущені 
-- виробником 'A'. Вивести: одне число для загальної середньої ціни. 
-- (Підказка: використовувати оператор UNION)

SELECT AVG(price) as total_avg_price
FROM (
    SELECT price FROM PC JOIN Product p ON PC.model = p.model WHERE p.maker = 'A'
    UNION ALL
    SELECT price FROM Laptop l JOIN Product p ON l.model = p.model WHERE p.maker = 'A'
) as combined_prices;
