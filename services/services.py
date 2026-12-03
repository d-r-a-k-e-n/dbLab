from dao.daos import (
    BusinessHoursDAO,
    CustomerDAO,
    ExerciseMachineDAO,
    ProgramDAO,
    ProgramDetailsDAO,
    ServiceDAO,
    SubscriptionDAO,
    SubscriptionServiceDAO,
    TrainerDAO,
    TrainerWorkingHoursDAO,
)
from dto.dtos import (
    BusinessHoursDTO,
    CustomerDTO,
    ExerciseMachineDTO,
    ProgramDetailsDTO,
    ProgramDTO,
    ProgramWithMachinesDTO,
    ServiceDTO,
    SubscriptionDTO,
    SubscriptionServiceDTO,
    SubscriptionWithCustomersDTO,
    SubscriptionWithServicesDTO,
    TrainerDTO,
    TrainerWithWorkingHoursDTO,
    TrainerWorkingHoursDTO,
)


class BusinessHoursService:
    def __init__(self):
        self.dao = BusinessHoursDAO()

    def get_all(self) -> list[BusinessHoursDTO]:
        return [BusinessHoursDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> BusinessHoursDTO | None:
        row = self.dao.find_by_id(entity_id)
        return BusinessHoursDTO.from_row(row) if row else None

    def create(self, data: dict) -> BusinessHoursDTO:
        return BusinessHoursDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> BusinessHoursDTO | None:
        row = self.dao.update(entity_id, data)
        return BusinessHoursDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)


class ServiceService:
    def __init__(self):
        self.dao = ServiceDAO()

    def get_all(self) -> list[ServiceDTO]:
        return [ServiceDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> ServiceDTO | None:
        row = self.dao.find_by_id(entity_id)
        return ServiceDTO.from_row(row) if row else None

    def create(self, data: dict) -> ServiceDTO:
        return ServiceDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> ServiceDTO | None:
        row = self.dao.update(entity_id, data)
        return ServiceDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)


class ExerciseMachineService:
    def __init__(self):
        self.dao = ExerciseMachineDAO()

    def get_all(self) -> list[ExerciseMachineDTO]:
        return [ExerciseMachineDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> ExerciseMachineDTO | None:
        row = self.dao.find_by_id(entity_id)
        return ExerciseMachineDTO.from_row(row) if row else None

    def create(self, data: dict) -> ExerciseMachineDTO:
        return ExerciseMachineDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> ExerciseMachineDTO | None:
        row = self.dao.update(entity_id, data)
        return ExerciseMachineDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)


class TrainerService:
    def __init__(self):
        self.dao = TrainerDAO()

    def get_all(self) -> list[TrainerDTO]:
        return [TrainerDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> TrainerDTO | None:
        row = self.dao.find_by_id(entity_id)
        return TrainerDTO.from_row(row) if row else None

    def create(self, data: dict) -> TrainerDTO:
        return TrainerDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> TrainerDTO | None:
        row = self.dao.update(entity_id, data)
        return TrainerDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)

    def get_all_with_working_hours(self) -> list[TrainerWithWorkingHoursDTO]:
        rows = self.dao.find_all_with_working_hours()
        grouped: dict[int, TrainerWithWorkingHoursDTO] = {}

        for row in rows:
            trainer_id = row["trainer_id"]
            if trainer_id not in grouped:
                grouped[trainer_id] = TrainerWithWorkingHoursDTO(
                    trainer=TrainerDTO(id=trainer_id, full_name=row["full_name"]),
                    working_hours=[],
                )
            if row["wh_id"] is not None:
                grouped[trainer_id].working_hours.append(
                    TrainerWorkingHoursDTO(
                        id=row["wh_id"],
                        day=row["day"],
                        start=str(row["start"]) if row["start"] else None,
                        end=str(row["end"]) if row["end"] else None,
                        trainers_id=row["trainers_id"],
                    )
                )
        return list(grouped.values())


class TrainerWorkingHoursService:
    def __init__(self):
        self.dao = TrainerWorkingHoursDAO()

    def get_all(self) -> list[TrainerWorkingHoursDTO]:
        return [TrainerWorkingHoursDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> TrainerWorkingHoursDTO | None:
        row = self.dao.find_by_id(entity_id)
        return TrainerWorkingHoursDTO.from_row(row) if row else None

    def create(self, data: dict) -> TrainerWorkingHoursDTO:
        return TrainerWorkingHoursDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> TrainerWorkingHoursDTO | None:
        row = self.dao.update(entity_id, data)
        return TrainerWorkingHoursDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)


class SubscriptionService:
    def __init__(self):
        self.dao = SubscriptionDAO()

    def get_all(self) -> list[SubscriptionDTO]:
        return [SubscriptionDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> SubscriptionDTO | None:
        row = self.dao.find_by_id(entity_id)
        return SubscriptionDTO.from_row(row) if row else None

    def create(self, data: dict) -> SubscriptionDTO:
        return SubscriptionDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> SubscriptionDTO | None:
        row = self.dao.update(entity_id, data)
        return SubscriptionDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)

    def get_all_with_customers(self) -> list[SubscriptionWithCustomersDTO]:
        rows = self.dao.find_all_with_customers()
        grouped: dict[int, SubscriptionWithCustomersDTO] = {}

        for row in rows:
            sub_id = row["subscription_id"]
            if sub_id not in grouped:
                grouped[sub_id] = SubscriptionWithCustomersDTO(
                    subscription=SubscriptionDTO(
                        id=sub_id,
                        name=row["subscription_name"],
                        type_of_training=row["type_of_training"],
                        allowed_visits=row["allowed_visits"],
                    ),
                    customers=[],
                )
            if row["customer_id"] is not None:
                grouped[sub_id].customers.append(
                    CustomerDTO(
                        id=row["customer_id"],
                        full_name=row["full_name"],
                        phone=row["phone"],
                        subscription_id=row["subscription_id"],
                    )
                )
        return list(grouped.values())

    def get_all_with_services(self) -> list[SubscriptionWithServicesDTO]:
        rows = self.dao.find_all_with_services()
        grouped: dict[int, SubscriptionWithServicesDTO] = {}

        for row in rows:
            sub_id = row["subscription_id"]
            if sub_id not in grouped:
                grouped[sub_id] = SubscriptionWithServicesDTO(
                    subscription=SubscriptionDTO(
                        id=sub_id,
                        name=row["subscription_name"],
                        type_of_training=row["type_of_training"],
                        allowed_visits=row["allowed_visits"],
                    ),
                    services=[],
                )
            if row["service_id"] is not None:
                grouped[sub_id].services.append(
                    ServiceDTO(
                        id=row["service_id"],
                        name=row["service_name"],
                        description=row["description"],
                        is_available=row["is_available"],
                    )
                )
        return list(grouped.values())


class SubscriptionServiceLinkService:
    def __init__(self):
        self.dao = SubscriptionServiceDAO()

    def get_all(self) -> list[SubscriptionServiceDTO]:
        return [SubscriptionServiceDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> SubscriptionServiceDTO | None:
        row = self.dao.find_by_id(entity_id)
        return SubscriptionServiceDTO.from_row(row) if row else None

    def create(self, data: dict) -> SubscriptionServiceDTO:
        return SubscriptionServiceDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> SubscriptionServiceDTO | None:
        row = self.dao.update(entity_id, data)
        return SubscriptionServiceDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)


class CustomerService:
    def __init__(self):
        self.dao = CustomerDAO()

    def get_all(self) -> list[CustomerDTO]:
        return [CustomerDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> CustomerDTO | None:
        row = self.dao.find_by_id(entity_id)
        return CustomerDTO.from_row(row) if row else None

    def create(self, data: dict) -> CustomerDTO:
        return CustomerDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> CustomerDTO | None:
        row = self.dao.update(entity_id, data)
        return CustomerDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)


class ProgramService:
    def __init__(self):
        self.dao = ProgramDAO()

    def get_all(self) -> list[ProgramDTO]:
        return [ProgramDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> ProgramDTO | None:
        row = self.dao.find_by_id(entity_id)
        return ProgramDTO.from_row(row) if row else None

    def create(self, data: dict) -> ProgramDTO:
        return ProgramDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> ProgramDTO | None:
        row = self.dao.update(entity_id, data)
        return ProgramDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)

    def get_all_with_machines(self) -> list[ProgramWithMachinesDTO]:
        rows = self.dao.find_all_with_machines()
        grouped: dict[int, ProgramWithMachinesDTO] = {}

        for row in rows:
            program_id = row["program_id"]
            if program_id not in grouped:
                grouped[program_id] = ProgramWithMachinesDTO(
                    program=ProgramDTO(
                        id=program_id,
                        name=row["program_name"],
                        is_individual=row["is_individual"],
                        customer_id=row["customer_id"],
                    ),
                    machines=[],
                )
            if row["machine_id"] is not None:
                grouped[program_id].machines.append(
                    {
                        "detail_id": row["detail_id"],
                        "settings": row["settings"],
                        "machine": ExerciseMachineDTO(
                            id=row["machine_id"],
                            name=row["machine_name"],
                            quantity=row["quantity"],
                        ).to_dict(),
                    }
                )
        return list(grouped.values())


class ProgramDetailsService:
    def __init__(self):
        self.dao = ProgramDetailsDAO()

    def get_all(self) -> list[ProgramDetailsDTO]:
        return [ProgramDetailsDTO.from_row(r) for r in self.dao.find_all()]

    def get_by_id(self, entity_id: int) -> ProgramDetailsDTO | None:
        row = self.dao.find_by_id(entity_id)
        return ProgramDetailsDTO.from_row(row) if row else None

    def create(self, data: dict) -> ProgramDetailsDTO:
        return ProgramDetailsDTO.from_row(self.dao.create(data))

    def update(self, entity_id: int, data: dict) -> ProgramDetailsDTO | None:
        row = self.dao.update(entity_id, data)
        return ProgramDetailsDTO.from_row(row) if row else None

    def delete(self, entity_id: int) -> bool:
        return self.dao.delete(entity_id)
