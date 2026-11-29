import sqlite3
from app.models.appointment import Appointment


class AppointmentRepository:
    def __init__(self, db_path="clinic.db"):
        self.conn = sqlite3.connect(db_path,check_same_thread=False)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS appointments ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "patient_id INTEGER NOT NULL, doctor_id INTEGER NOT NULL, "
            "slot TEXT NOT NULL, status TEXT NOT NULL)"
        )
        self.conn.commit()

    def add(self, appt: Appointment) -> Appointment:
        cur = self.conn.execute(
            "INSERT INTO appointments (patient_id, doctor_id, slot, status) "
            "VALUES (?, ?, ?, ?)",
            (appt.patient_id, appt.doctor_id, appt.slot, appt.status),
        )
        self.conn.commit()
        appt.id = cur.lastrowid
        return appt

    def is_slot_taken(self, doctor_id, slot) -> bool:
        row = self.conn.execute(
            "SELECT 1 FROM appointments "
            "WHERE doctor_id = ? AND slot = ? AND status = 'booked'",
            (doctor_id, slot),
        ).fetchone()
        return row is not None

    def get(self, appt_id):
        r = self.conn.execute(
            "SELECT id, patient_id, doctor_id, slot, status "
            "FROM appointments WHERE id = ?",
            (appt_id,),
        ).fetchone()
        if r is None:
            return None
        return Appointment(id=r[0], patient_id=r[1], doctor_id=r[2], slot=r[3], status=r[4])

    def update_status(self, appt_id, status):
        self.conn.execute(
            "UPDATE appointments SET status = ? WHERE id = ?", (status, appt_id)
        )
        self.conn.commit()