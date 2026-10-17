BEGIN;

-- 1. ВИДАЛЕННЯ ТАБЛИЦЬ (у зворотному порядку до їх створення, щоб уникнути конфліктів FOREIGN KEY)
DROP TABLE IF EXISTS public.program_details CASCADE;
DROP TABLE IF EXISTS public.program CASCADE;
DROP TABLE IF EXISTS public.customers CASCADE;
DROP TABLE IF EXISTS public.subscriptions_services CASCADE;
DROP TABLE IF EXISTS public.trainer_working_hours CASCADE;
DROP TABLE IF EXISTS public.exercise_machines CASCADE;
DROP TABLE IF EXISTS public.trainers CASCADE;
DROP TABLE IF EXISTS public.subscriptions CASCADE;
DROP TABLE IF EXISTS public.services CASCADE;
DROP TABLE IF EXISTS public.business_hours CASCADE;

CREATE TABLE IF NOT EXISTS public.business_hours (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    day text,
    start time without time zone,
    "end" time without time zone,
    PRIMARY KEY (id)
);

CREATE TABLE IF NOT EXISTS public.services (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    name text NOT NULL,
    description text,
    is_available boolean NOT NULL DEFAULT true,
    PRIMARY KEY (id),
    CONSTRAINT service_name UNIQUE (name)
);

CREATE TABLE IF NOT EXISTS public.exercise_machines (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    name text NOT NULL,
    quantity integer NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE IF NOT EXISTS public.trainers (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    full_name text NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE IF NOT EXISTS public.trainer_working_hours (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    day text NOT NULL,
    start time without time zone NOT NULL,
    "end" time without time zone NOT NULL,
    trainers_id integer NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY (trainers_id) REFERENCES public.trainers (id)
);

CREATE TABLE IF NOT EXISTS public.subscriptions (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    name text NOT NULL,
    type_of_training text NOT NULL,
    allowed_visits integer NOT NULL,
    PRIMARY KEY (id),
    CONSTRAINT subscription_name UNIQUE (name)
);

CREATE TABLE IF NOT EXISTS public.subscriptions_services (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    subscriptions_id integer NOT NULL,
    services_id integer NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY (subscriptions_id) REFERENCES public.subscriptions (id),
    FOREIGN KEY (services_id) REFERENCES public.services (id)
);

CREATE TABLE IF NOT EXISTS public.customers (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    full_name text,
    phone text,
    subscription_id integer,
    PRIMARY KEY (id),
    CONSTRAINT phone UNIQUE (phone),
    FOREIGN KEY (subscription_id) REFERENCES public.subscriptions (id)
);

CREATE TABLE IF NOT EXISTS public.program (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    name text NOT NULL,
    is_individual boolean DEFAULT false,
    customer_id integer,
    PRIMARY KEY (id),
    FOREIGN KEY (customer_id) REFERENCES public.customers (id)
);

CREATE TABLE IF NOT EXISTS public.program_details (
    id integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    program_id integer NOT NULL,
    exercise_machines_id integer NOT NULL,
    settings text,
    PRIMARY KEY (id),
    FOREIGN KEY (program_id) REFERENCES public.program (id),
    FOREIGN KEY (exercise_machines_id) REFERENCES public.exercise_machines (id)
);

INSERT INTO public.business_hours (day, start, "end") VALUES
('Monday', '08:00', '22:00'), ('Tuesday', '08:00', '22:00'), ('Wednesday', '08:00', '22:00'),
('Thursday', '08:00', '22:00'), ('Friday', '08:00', '22:00'), ('Saturday', '09:00', '20:00'),
('Sunday', '10:00', '18:00');

INSERT INTO public.services (name, description, is_available) VALUES
('Gym', 'Access to all weights', true),
('Yoga', 'Group yoga classes', true),
('Swimming Pool', 'Olympic size pool', true),
('Sauna', 'Finnish sauna', true),
('Boxing', 'Boxing ring and bags', true),
('Crossfit', 'High intensity training', true),
('Pilates', 'Core strength', true),
('Massage', 'Sports massage', false),
('Zumba', 'Dance fitness', true),
('Personal Training', 'Individual session', true);

INSERT INTO public.exercise_machines (name, quantity) VALUES
('Treadmill', 10), ('Bench Press', 4), ('Leg Press', 2), ('Dumbbells Set', 5),
('Lat Pulldown', 3), ('Stationary Bike', 8), ('Elliptical', 6), ('Squat Rack', 3),
('Rowing Machine', 4), ('Cable Crossover', 2);

INSERT INTO public.trainers (full_name) VALUES
('Олександр Коваленко'), ('Марія Петренко'), ('Іван Сидоренко'), ('Дмитро Бондар'),
('Олена Ткаченко'), ('Сергій Мороз'), ('Андрій Шевченко'), ('Юлія Кравчук'),
('Артем Павлов'), ('Наталія Лисиця');

INSERT INTO public.trainer_working_hours (day, start, "end", trainers_id) VALUES
('Monday', '08:00', '14:00', 1), ('Monday', '14:00', '20:00', 2),
('Tuesday', '09:00', '15:00', 3), ('Wednesday', '10:00', '16:00', 4),
('Thursday', '12:00', '18:00', 5), ('Friday', '08:00', '14:00', 6),
('Saturday', '10:00', '15:00', 7), ('Sunday', '10:00', '14:00', 8),
('Monday', '16:00', '22:00', 9), ('Wednesday', '08:00', '14:00', 10);

INSERT INTO public.subscriptions (name, type_of_training, allowed_visits) VALUES
('Basic Monthly', 'General', 12),
('Standard Monthly', 'General', 30),
('Premium Yearly', 'All access', 365),
('Yoga Pass', 'Specialized', 8),
('Swim Only', 'Pool', 10),
('Weekend Warrior', 'Weekend', 8),
('Corporate', 'General', 100),
('Student', 'General', 15),
('VIP Black', 'All access', 999),
('Boxing Club', 'Specialized', 12);

INSERT INTO public.subscriptions_services (subscriptions_id, services_id) VALUES
(1, 1), (2, 1), (2, 4), (3, 1), (3, 2), (3, 3), (3, 4), (4, 2), (5, 3), (9, 1), (9, 3), (9, 5);

INSERT INTO public.customers (full_name, phone, subscription_id) VALUES
('Віталій Кличко', '+380501111111', 9),
('Олег Скрипка', '+380502222222', 3),
('Тіна Кароль', '+380503333333', 4),
('Василь Вірастюк', '+380504444444', 9),
('Святослав Вакарчук', '+380505555555', 2),
('Джамала', '+380506666666', 2),
('Михайло Мудрик', '+380507777777', 10),
('Олександр Усик', '+380508888888', 9),
('Андрій Лунін', '+380509999999', 3),
('Сергій Притула', '+380500000000', 1);

INSERT INTO public.program (name, is_individual, customer_id) VALUES
('Mass Gain', true, 1),
('Weight Loss', true, 2),
('Yoga Basics', false, 3),
('Strength Training', true, 4),
('Cardio Endurance', false, 5),
('Full Body Tone', false, 6),
('Pro Boxing Speed', true, 7),
('Heavyweight Power', true, 8),
('Agility Drill', true, 9),
('General Health', false, 10);

INSERT INTO public.program_details (program_id, exercise_machines_id, settings) VALUES
(1, 2, '4 sets, 8 reps, 80kg'), (1, 8, '5 sets, 5 reps, 100kg'),
(2, 1, '30 mins, speed 10'), (2, 6, '20 mins, level 5'),
(4, 2, '10 sets, 3 reps, Max weight'), (7, 5, '3 sets, 15 reps'),
(8, 3, '4 sets, 10 reps, 120kg'), (8, 8, '6 sets, 4 reps, 140kg'),
(9, 7, '15 mins high intensity'), (10, 1, '10 mins light walk');

-- Індекс для прискорення пошуку клієнта за повним ім'ям (часта операція на рецепції)
CREATE INDEX IF NOT EXISTS idx_customers_full_name ON public.customers (full_name);

-- Індекс для прискорення пошуку розкладу тренерів по конкретних днях
CREATE INDEX IF NOT EXISTS idx_trainer_working_hours_day ON public.trainer_working_hours (day);

COMMIT;
