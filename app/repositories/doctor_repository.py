import sqlite3
from app.models.doctor import Doctor


class DoctorRepository:
    def __init__(self, db_path="clinic.db"):
        self.conn = sqlite3.connect(db_path,check_same_thread=False)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS doctors ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "name TEXT NOT NULL, specialty TEXT NOT NULL, "
            "availability TEXT NOT NULL)"
        )
        self.conn.commit()

    def add(self, doctor: Doctor) -> Doctor:
        cur = self.conn.execute(
            "INSERT INTO doctors (name, specialty, availability) VALUES (?, ?, ?)",
            (doctor.name, doctor.specialty, doctor.availability),
        )
        self.conn.commit()
        doctor.id = cur.lastrowid
        return doctor