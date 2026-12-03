-- Завдання 2.e.
-- Курсор: динамічне створення 2 таблиць зі штампом часу
-- (структура як у exercise_machines) і випадковий розподіл рядків.

CREATE OR REPLACE PROCEDURE sp_split_machines_by_cursor()
LANGUAGE plpgsql AS $$
DECLARE
    v_timestamp text;
    v_table_1 text;
    v_table_2 text;
    rec RECORD;
    cur_machines CURSOR FOR SELECT id, name, quantity FROM public.exercise_machines;
BEGIN
    v_timestamp := to_char(CLOCK_TIMESTAMP(), 'YYYYMMDD_HH24MISS');
    v_table_1 := 'exercise_machines_part1_' || v_timestamp;
    v_table_2 := 'exercise_machines_part2_' || v_timestamp;

    EXECUTE format('CREATE TABLE %I (LIKE public.exercise_machines INCLUDING ALL);', v_table_1);
    EXECUTE format('CREATE TABLE %I (LIKE public.exercise_machines INCLUDING ALL);', v_table_2);

    OPEN cur_machines;
    LOOP
        FETCH cur_machines INTO rec;
        EXIT WHEN NOT FOUND;

        IF random() < 0.5 THEN
            EXECUTE format(
                'INSERT INTO %I (id, name, quantity) OVERRIDING SYSTEM VALUE VALUES ($1, $2, $3)',
                v_table_1
            ) USING rec.id, rec.name, rec.quantity;
        ELSE
            EXECUTE format(
                'INSERT INTO %I (id, name, quantity) OVERRIDING SYSTEM VALUE VALUES ($1, $2, $3)',
                v_table_2
            ) USING rec.id, rec.name, rec.quantity;
        END IF;
    END LOOP;
    CLOSE cur_machines;

    RAISE NOTICE 'Таблиці % та % успішно створені та наповнені.', v_table_1, v_table_2;
END;
$$;

-- Приклад виклику:
-- CALL sp_split_machines_by_cursor();
