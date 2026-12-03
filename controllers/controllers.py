from flask import Blueprint, jsonify, request

from services.services import (
    BusinessHoursService,
    CustomerService,
    ExerciseMachineService,
    ProgramDetailsService,
    ProgramService,
    ServiceService,
    SubscriptionService,
    SubscriptionServiceLinkService,
    TrainerService,
    TrainerWorkingHoursService,
)


def _dto_list(items):
    return jsonify([item.to_dict() for item in items])


def _not_found(name: str = "Resource"):
    return jsonify({"error": f"{name} not found"}), 404


def _register_list_create(bp: Blueprint, service, resource_name: str):
    @bp.get("")
    def get_all():
        return _dto_list(service.get_all())

    @bp.post("")
    def create():
        data = request.get_json(force=True, silent=True) or {}
        item = service.create(data)
        return jsonify(item.to_dict()), 201


def _register_item_routes(bp: Blueprint, service, resource_name: str):
    @bp.get("/<int:entity_id>")
    def get_one(entity_id: int):
        item = service.get_by_id(entity_id)
        if not item:
            return _not_found(resource_name)
        return jsonify(item.to_dict())

    @bp.put("/<int:entity_id>")
    def update(entity_id: int):
        data = request.get_json(force=True, silent=True) or {}
        item = service.update(entity_id, data)
        if not item:
            return _not_found(resource_name)
        return jsonify(item.to_dict())

    @bp.delete("/<int:entity_id>")
    def delete(entity_id: int):
        deleted = service.delete(entity_id)
        if not deleted:
            return _not_found(resource_name)
        return jsonify({"message": f"{resource_name} deleted"}), 200


def register_crud_routes(bp: Blueprint, service, resource_name: str):
    _register_list_create(bp, service, resource_name)
    _register_item_routes(bp, service, resource_name)


# --- Blueprints ---

business_hours_bp = Blueprint("business_hours", __name__, url_prefix="/api/business-hours")
register_crud_routes(business_hours_bp, BusinessHoursService(), "BusinessHours")

services_bp = Blueprint("services", __name__, url_prefix="/api/services")
register_crud_routes(services_bp, ServiceService(), "Service")

exercise_machines_bp = Blueprint(
    "exercise_machines", __name__, url_prefix="/api/exercise-machines"
)
register_crud_routes(exercise_machines_bp, ExerciseMachineService(), "ExerciseMachine")

trainers_bp = Blueprint("trainers", __name__, url_prefix="/api/trainers")
_trainer_service = TrainerService()
_register_list_create(trainers_bp, _trainer_service, "Trainer")


@trainers_bp.get("/with-working-hours")
def trainers_with_working_hours():
    """M:1 — для кожного тренера його робочі години."""
    items = _trainer_service.get_all_with_working_hours()
    return jsonify([item.to_dict() for item in items])


_register_item_routes(trainers_bp, _trainer_service, "Trainer")

trainer_working_hours_bp = Blueprint(
    "trainer_working_hours", __name__, url_prefix="/api/trainer-working-hours"
)
register_crud_routes(
    trainer_working_hours_bp, TrainerWorkingHoursService(), "TrainerWorkingHours"
)

subscriptions_bp = Blueprint("subscriptions", __name__, url_prefix="/api/subscriptions")
_subscription_service = SubscriptionService()
_register_list_create(subscriptions_bp, _subscription_service, "Subscription")


@subscriptions_bp.get("/with-customers")
def subscriptions_with_customers():
    """M:1 — для кожного абонемента клієнти, які його мають."""
    items = _subscription_service.get_all_with_customers()
    return jsonify([item.to_dict() for item in items])


@subscriptions_bp.get("/with-services")
def subscriptions_with_services():
    """M:M — для кожного абонемента послуги зі стикувальної таблиці."""
    items = _subscription_service.get_all_with_services()
    return jsonify([item.to_dict() for item in items])


_register_item_routes(subscriptions_bp, _subscription_service, "Subscription")

subscriptions_services_bp = Blueprint(
    "subscriptions_services",
    __name__,
    url_prefix="/api/subscriptions-services",
)
register_crud_routes(
    subscriptions_services_bp,
    SubscriptionServiceLinkService(),
    "SubscriptionService",
)

customers_bp = Blueprint("customers", __name__, url_prefix="/api/customers")
register_crud_routes(customers_bp, CustomerService(), "Customer")

programs_bp = Blueprint("programs", __name__, url_prefix="/api/programs")
_program_service = ProgramService()
_register_list_create(programs_bp, _program_service, "Program")


@programs_bp.get("/with-machines")
def programs_with_machines():
    """M:M — для кожної програми тренажери через program_details."""
    items = _program_service.get_all_with_machines()
    return jsonify([item.to_dict() for item in items])


_register_item_routes(programs_bp, _program_service, "Program")

program_details_bp = Blueprint(
    "program_details", __name__, url_prefix="/api/program-details"
)
register_crud_routes(program_details_bp, ProgramDetailsService(), "ProgramDetails")


ALL_BLUEPRINTS = [
    business_hours_bp,
    services_bp,
    exercise_machines_bp,
    trainers_bp,
    trainer_working_hours_bp,
    subscriptions_bp,
    subscriptions_services_bp,
    customers_bp,
    programs_bp,
    program_details_bp,
]
