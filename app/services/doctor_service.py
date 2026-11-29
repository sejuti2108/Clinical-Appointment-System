from app.models.doctor import Doctor


class DoctorService:
    def __init__(self, repository):
        self.repository = repository

    def add_doctor(self, name, specialty, availability):
        if not name or not name.strip():
            raise ValueError("Name and specialty are required")
        if not specialty or not specialty.strip():
            raise ValueError("Name and specialty are required")
        if not availability or not availability.strip():
            raise ValueError("Availability is required")
        return self.repository.add(
            Doctor(name=name, specialty=specialty, availability=availability)
        )
    