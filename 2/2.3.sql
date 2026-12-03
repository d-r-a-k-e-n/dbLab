-- Завдання 2.c.
-- Пакетна вставка 10 рядків у services у форматі NonameN.

CREATE OR REPLACE PROCEDURE sp_insert_ten_nonames()
LANGUAGE plpgsql AS $$
DECLARE
    v_start_index integer;
    i integer;
BEGIN
    SELECT COALESCE(MAX(id), 0) + 1 INTO v_start_index FROM public.services;

    FOR i IN 0..9 LOOP
        INSERT INTO public.services (name, description, is_available)
        VALUES ('Noname' || (v_start_index + i), 'Auto-generated service', true);
    END LOOP;
END;
$$;

-- Приклад виклику:
-- CALL sp_insert_ten_nonames();
