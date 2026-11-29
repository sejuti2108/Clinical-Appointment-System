import sqlite3
from app.models.patient import Patient


class PatientService:
    def __init__(self, repository):
        self.repository = repository

    def register(self, name, phone):
        if not name or not name.strip():
            raise ValueError("Name and phone are required")
        if not phone or not phone.strip():
            raise ValueError("Name and phone are required")
        try:
            return self.repository.add(Patient(name=name, phone=phone))
        except sqlite3.IntegrityError:
            raise ValueError("Phone already registered")

    def search(self, term):
        return self.repository.search(term)