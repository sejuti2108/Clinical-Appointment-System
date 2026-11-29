from app.models.doctor import Doctor


class DoctorService:
    def __init__(self, repository):
        self.repository = repository

    def add_doctor(self, name, specialty, availability):
        return self.repository.add(Doctor(name=name, specialty=specialty, availability=availability))