import sqlite3
from app.models.patient import Patient


class PatientRepository:
    def __init__(self, db_path="clinic.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS patients ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "name TEXT NOT NULL, phone TEXT NOT NULL UNIQUE)"
        )
        self.conn.commit()

    def add(self, patient: Patient) -> Patient:
        cur = self.conn.execute(
            "INSERT INTO patients (name, phone) VALUES (?, ?)",
            (patient.name, patient.phone),
        )
        self.conn.commit()
        patient.id = cur.lastrowid
        return patient