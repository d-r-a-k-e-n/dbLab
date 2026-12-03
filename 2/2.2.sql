-- Завдання 2.b.
-- Зв'язок M:M: вставка в subscriptions_services за назвами
-- абонемента та послуги (а не за id).

CREATE OR REPLACE PROCEDURE sp_link_subscription_service_by_names(
    p_sub_name text,
    p_service_name text
)
LANGUAGE plpgsql AS $$
DECLARE
    v_sub_id integer;
    v_service_id integer;
BEGIN
    SELECT id INTO v_sub_id FROM public.subscriptions WHERE name = p_sub_name;
    IF v_sub_id IS NULL THEN
        RAISE EXCEPTION 'Абонемент з назвою "%" не знайдено!', p_sub_name;
    END IF;

    SELECT id INTO v_service_id FROM public.services WHERE name = p_service_name;
    IF v_service_id IS NULL THEN
        RAISE EXCEPTION 'Послугу з назвою "%" не знайдено!', p_service_name;
    END IF;

    INSERT INTO public.subscriptions_services (subscriptions_id, services_id)
    VALUES (v_sub_id, v_service_id);
END;
$$;

-- Приклад виклику:
-- CALL sp_link_subscription_service_by_names('Basic Monthly', 'Gym');
