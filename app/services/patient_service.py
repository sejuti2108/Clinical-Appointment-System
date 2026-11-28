from app.models.patient import Patient


class PatientService:
    def __init__(self, repository):
        self.repository = repository

    def register(self, name, phone):
        return self.repository.add(Patient(name=name, phone=phone))