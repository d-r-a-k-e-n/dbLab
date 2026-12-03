-- Завдання 3.c.
-- Заборона будь-якої модифікації (UPDATE/DELETE) у business_hours.

CREATE OR REPLACE FUNCTION trg_fn_prevent_table_modification()
RETURNS TRIGGER
LANGUAGE plpgsql AS $$
BEGIN
    RAISE EXCEPTION 'Будь-яка модифікація (UPDATE/DELETE) даних у таблиці "%" суворо заборонена!', TG_TABLE_NAME;
END;
$$;

CREATE OR REPLACE TRIGGER trg_business_hours_read_only
BEFORE UPDATE OR DELETE ON public.business_hours
FOR EACH ROW
EXECUTE FUNCTION trg_fn_prevent_table_modification();
