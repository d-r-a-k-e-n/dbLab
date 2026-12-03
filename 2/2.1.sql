-- Завдання 2.a.
-- Параметризована вставка нового тренажера.

CREATE OR REPLACE PROCEDURE sp_insert_exercise_machine(
    p_name text,
    p_quantity integer
)
LANGUAGE plpgsql AS $$
BEGIN
    INSERT INTO public.exercise_machines (name, quantity)
    VALUES (p_name, p_quantity);
END;
$$;

-- Приклад виклику:
-- CALL sp_insert_exercise_machine('Smith Machine', 2);
