from config.database import get_cursor
from dao.base_dao import BaseDAO


class BusinessHoursDAO(BaseDAO):
    table_name = "business_hours"
    columns = ["day", "start", "end"]


class ServiceDAO(BaseDAO):
    table_name = "services"
    columns = ["name", "description", "is_available"]


class ExerciseMachineDAO(BaseDAO):
    table_name = "exercise_machines"
    columns = ["name", "quantity"]


class TrainerDAO(BaseDAO):
    table_name = "trainers"
    columns = ["full_name"]

    def find_all_with_working_hours(self) -> list[dict]:
        with get_cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    t.id AS trainer_id,
                    t.full_name,
                    wh.id AS wh_id,
                    wh.day,
                    wh.start,
                    wh."end",
                    wh.trainers_id
                FROM trainers t
                LEFT JOIN trainer_working_hours wh ON wh.trainers_id = t.id
                ORDER BY t.id, wh.id
                """
            )
            return cursor.fetchall()


class TrainerWorkingHoursDAO(BaseDAO):
    table_name = "trainer_working_hours"
    columns = ["day", "start", "end", "trainers_id"]


class SubscriptionDAO(BaseDAO):
    table_name = "subscriptions"
    columns = ["name", "type_of_training", "allowed_visits"]

    def find_all_with_customers(self) -> list[dict]:
        """M:1 — для кожного абонемента клієнти, які його мають."""
        with get_cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    s.id AS subscription_id,
                    s.name AS subscription_name,
                    s.type_of_training,
                    s.allowed_visits,
                    c.id AS customer_id,
                    c.full_name,
                    c.phone,
                    c.subscription_id
                FROM subscriptions s
                LEFT JOIN customers c ON c.subscription_id = s.id
                ORDER BY s.id, c.id
                """
            )
            return cursor.fetchall()

    def find_all_with_services(self) -> list[dict]:
        """M:M — для кожного абонемента послуги через стикувальну таблицю."""
        with get_cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    s.id AS subscription_id,
                    s.name AS subscription_name,
                    s.type_of_training,
                    s.allowed_visits,
                    srv.id AS service_id,
                    srv.name AS service_name,
                    srv.description,
                    srv.is_available
                FROM subscriptions s
                LEFT JOIN subscriptions_services ss ON ss.subscriptions_id = s.id
                LEFT JOIN services srv ON srv.id = ss.services_id
                ORDER BY s.id, srv.id
                """
            )
            return cursor.fetchall()


class SubscriptionServiceDAO(BaseDAO):
    table_name = "subscriptions_services"
    columns = ["subscriptions_id", "services_id"]


class CustomerDAO(BaseDAO):
    table_name = "customers"
    columns = ["full_name", "phone", "subscription_id"]


class ProgramDAO(BaseDAO):
    table_name = "program"
    columns = ["name", "is_individual", "customer_id"]

    def find_all_with_machines(self) -> list[dict]:
        """M:M — для кожної програми тренажери через program_details."""
        with get_cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    p.id AS program_id,
                    p.name AS program_name,
                    p.is_individual,
                    p.customer_id,
                    pd.id AS detail_id,
                    pd.settings,
                    em.id AS machine_id,
                    em.name AS machine_name,
                    em.quantity
                FROM program p
                LEFT JOIN program_details pd ON pd.program_id = p.id
                LEFT JOIN exercise_machines em ON em.id = pd.exercise_machines_id
                ORDER BY p.id, pd.id
                """
            )
            return cursor.fetchall()


class ProgramDetailsDAO(BaseDAO):
    table_name = "program_details"
    columns = ["program_id", "exercise_machines_id", "settings"]
