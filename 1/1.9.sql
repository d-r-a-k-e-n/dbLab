-- 9. БД «Фірма прий. вторсировини». Приймаючи, що прихід та розхід грошей на кожному 
-- пункті прийому фіксується не частіше одного разу на день (лише таблиці Income_o та 
-- Outcome_o), написати запит із такими вихідними даними: point (пункт), date (дата), 
-- inc (прихід), out (розхід). (Підказка: використовувати зовнішнє з’єднання та 
-- оператор CASE)

SELECT 
    COALESCE(i.point, o.point) as point, 
    COALESCE(i.date, o.date) as date, 
    COALESCE(i.inc, 0) as inc, 
    COALESCE(o."out", 0) as "out"
FROM Income_o i
FULL OUTER JOIN Outcome_o o ON i.point = o.point AND i.date = o.date;
