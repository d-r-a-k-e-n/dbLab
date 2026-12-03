-- Завдання 3.a.
-- Журнал зі штампом часу при видаленні з customers.

CREATE TABLE IF NOT EXISTS public.customers_deleted_log (
    log_id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    deleted_customer_id integer NOT NULL,
    full_name text,
    phone text,
    subscription_id integer,
    deleted_by text DEFAULT CURRENT_USER,
    deleted_at timestamp DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (log_id)
);

CREATE OR REPLACE FUNCTION trg_fn_log_customer_deletion()
RETURNS TRIGGER
LANGUAGE plpgsql AS $$
BEGIN
    INSERT INTO public.customers_deleted_log (
        deleted_customer_id,
        full_name,
        phone,
        subscription_id
    )
    VALUES (
        OLD.id,
        OLD.full_name,
        OLD.phone,
        OLD.subscription_id
    );
    RETURN OLD;
END;
$$;

CREATE OR REPLACE TRIGGER trg_customers_after_delete_log
AFTER DELETE ON public.customers
FOR EACH ROW
EXECUTE FUNCTION trg_fn_log_customer_deletion();
