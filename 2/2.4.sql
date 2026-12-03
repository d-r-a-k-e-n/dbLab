-- Завдання 2.d.
-- Користувацька функція Avg для allowed_visits
-- і процедура, що викликає цю функцію.

CREATE OR REPLACE FUNCTION fn_get_avg_allowed_visits()
RETURNS numeric(10,2)
LANGUAGE plpgsql AS $$
DECLARE
    v_avg numeric(10,2);
BEGIN
    SELECT AVG(allowed_visits) INTO v_avg FROM public.subscriptions;
    RETURN COALESCE(v_avg, 0.00);
END;
$$;

CREATE OR REPLACE PROCEDURE sp_calculate_and_fetch_avg(INOUT out_avg numeric(10,2) DEFAULT NULL)
LANGUAGE plpgsql AS $$
BEGIN
    SELECT fn_get_avg_allowed_visits() INTO out_avg;
END;
$$;

-- Приклади виклику:
-- SELECT fn_get_avg_allowed_visits();
-- CALL sp_calculate_and_fetch_avg(NULL);
