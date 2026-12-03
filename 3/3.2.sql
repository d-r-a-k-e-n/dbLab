-- Завдання 3.b.
-- Для trainers.full_name допускаються лише:
-- 'Svitlana', 'Petro', 'Olha', 'Taras'.

CREATE OR REPLACE FUNCTION trg_fn_check_allowed_trainer_names()
RETURNS TRIGGER
LANGUAGE plpgsql AS $$
BEGIN
    IF NEW.full_name NOT IN ('Svitlana', 'Petro', 'Olha', 'Taras') THEN
        RAISE EXCEPTION 'Помилка валідації! Ім''я "%" неприпустиме. Дозволені лише: Svitlana, Petro, Olha, Taras.', NEW.full_name;
    END IF;
    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER trg_trainers_validate_name
BEFORE INSERT OR UPDATE OF full_name ON public.trainers
FOR EACH ROW
EXECUTE FUNCTION trg_fn_check_allowed_trainer_names();
