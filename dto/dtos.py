from dataclasses import asdict, dataclass, field
from datetime import time
from typing import Any, Optional


def _time_to_str(value: Any) -> Optional[str]:
    if value is None:
        return None
    if isinstance(value, time):
        return value.strftime("%H:%M:%S")
    return str(value)


@dataclass
class BusinessHoursDTO:
    id: Optional[int] = None
    day: Optional[str] = None
    start: Optional[str] = None
    end: Optional[str] = None

    @classmethod
    def from_row(cls, row: dict) -> "BusinessHoursDTO":
        return cls(
            id=row.get("id"),
            day=row.get("day"),
            start=_time_to_str(row.get("start")),
            end=_time_to_str(row.get("end")),
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class ServiceDTO:
    id: Optional[int] = None
    name: Optional[str] = None
    description: Optional[str] = None
    is_available: Optional[bool] = None

    @classmethod
    def from_row(cls, row: dict) -> "ServiceDTO":
        return cls(
            id=row.get("id"),
            name=row.get("name"),
            description=row.get("description"),
            is_available=row.get("is_available"),
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class ExerciseMachineDTO:
    id: Optional[int] = None
    name: Optional[str] = None
    quantity: Optional[int] = None

    @classmethod
    def from_row(cls, row: dict) -> "ExerciseMachineDTO":
        return cls(
            id=row.get("id"),
            name=row.get("name"),
            quantity=row.get("quantity"),
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class TrainerDTO:
    id: Optional[int] = None
    full_name: Optional[str] = None

    @classmethod
    def from_row(cls, row: dict) -> "TrainerDTO":
        return cls(id=row.get("id"), full_name=row.get("full_name"))

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class TrainerWorkingHoursDTO:
    id: Optional[int] = None
    day: Optional[str] = None
    start: Optional[str] = None
    end: Optional[str] = None
    trainers_id: Optional[int] = None

    @classmethod
    def from_row(cls, row: dict) -> "TrainerWorkingHoursDTO":
        return cls(
            id=row.get("id"),
            day=row.get("day"),
            start=_time_to_str(row.get("start")),
            end=_time_to_str(row.get("end")),
            trainers_id=row.get("trainers_id"),
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class SubscriptionDTO:
    id: Optional[int] = None
    name: Optional[str] = None
    type_of_training: Optional[str] = None
    allowed_visits: Optional[int] = None

    @classmethod
    def from_row(cls, row: dict) -> "SubscriptionDTO":
        return cls(
            id=row.get("id"),
            name=row.get("name"),
            type_of_training=row.get("type_of_training"),
            allowed_visits=row.get("allowed_visits"),
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class SubscriptionServiceDTO:
    id: Optional[int] = None
    subscriptions_id: Optional[int] = None
    services_id: Optional[int] = None

    @classmethod
    def from_row(cls, row: dict) -> "SubscriptionServiceDTO":
        return cls(
            id=row.get("id"),
            subscriptions_id=row.get("subscriptions_id"),
            services_id=row.get("services_id"),
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class CustomerDTO:
    id: Optional[int] = None
    full_name: Optional[str] = None
    phone: Optional[str] = None
    subscription_id: Optional[int] = None

    @classmethod
    def from_row(cls, row: dict) -> "CustomerDTO":
        return cls(
            id=row.get("id"),
            full_name=row.get("full_name"),
            phone=row.get("phone"),
            subscription_id=row.get("subscription_id"),
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class ProgramDTO:
    id: Optional[int] = None
    name: Optional[str] = None
    is_individual: Optional[bool] = None
    customer_id: Optional[int] = None

    @classmethod
    def from_row(cls, row: dict) -> "ProgramDTO":
        return cls(
            id=row.get("id"),
            name=row.get("name"),
            is_individual=row.get("is_individual"),
            customer_id=row.get("customer_id"),
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class ProgramDetailsDTO:
    id: Optional[int] = None
    program_id: Optional[int] = None
    exercise_machines_id: Optional[int] = None
    settings: Optional[str] = None

    @classmethod
    def from_row(cls, row: dict) -> "ProgramDetailsDTO":
        return cls(
            id=row.get("id"),
            program_id=row.get("program_id"),
            exercise_machines_id=row.get("exercise_machines_id"),
            settings=row.get("settings"),
        )

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class SubscriptionWithCustomersDTO:
    """M:1 — абонемент і клієнти, які його мають."""
    subscription: SubscriptionDTO
    customers: list[CustomerDTO] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "subscription": self.subscription.to_dict(),
            "customers": [c.to_dict() for c in self.customers],
        }


@dataclass
class SubscriptionWithServicesDTO:
    """M:M — абонемент і послуги через стикувальну таблицю."""
    subscription: SubscriptionDTO
    services: list[ServiceDTO] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "subscription": self.subscription.to_dict(),
            "services": [s.to_dict() for s in self.services],
        }


@dataclass
class TrainerWithWorkingHoursDTO:
    """M:1 — тренер і його робочі години."""
    trainer: TrainerDTO
    working_hours: list[TrainerWorkingHoursDTO] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "trainer": self.trainer.to_dict(),
            "working_hours": [wh.to_dict() for wh in self.working_hours],
        }


@dataclass
class ProgramWithMachinesDTO:
    """M:M — програма і тренажери через program_details."""
    program: ProgramDTO
    machines: list[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "program": self.program.to_dict(),
            "machines": self.machines,
        }
