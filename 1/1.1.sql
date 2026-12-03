-- Завдання 1.
-- Додаткова таблиця customer_feedback (1:M до customers).
-- Цілісність без фізичного FOREIGN KEY — через тригери.

CREATE TABLE IF NOT EXISTS public.customer_feedback (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    customer_id integer NOT NULL,
    comment text NOT NULL,
    rating integer CHECK (rating BETWEEN 1 AND 5),
    created_at timestamp DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id)
);

-- Перевірка наявності customer_id перед INSERT/UPDATE відгуку
CREATE OR REPLACE FUNCTION trg_check_customer_exists()
RETURNS TRIGGER
LANGUAGE plpgsql AS $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM public.customers WHERE id = NEW.customer_id) THEN
        RAISE EXCEPTION 'Помилка цілісності: Клієнта з ID=% не існує в базі даних!', NEW.customer_id;
    END IF;
    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER trg_feedback_fk_check
BEFORE INSERT OR UPDATE ON public.customer_feedback
FOR EACH ROW EXECUTE FUNCTION trg_check_customer_exists();

-- Заборона видалення/зміни id клієнта, якщо є пов'язані відгуки
CREATE OR REPLACE FUNCTION trg_check_customer_delete()
RETURNS TRIGGER
LANGUAGE plpgsql AS $$
BEGIN
    IF EXISTS (SELECT 1 FROM public.customer_feedback WHERE customer_id = OLD.id) THEN
        RAISE EXCEPTION 'Заборонено видаляти або змінювати ID клієнта (ID=%): існують пов''язані відгуки!', OLD.id;
    END IF;
    RETURN OLD;
END;
$$;

CREATE OR REPLACE TRIGGER trg_customers_prevent_del_fk
BEFORE DELETE OR UPDATE OF id ON public.customers
FOR EACH ROW EXECUTE FUNCTION trg_check_customer_delete();
