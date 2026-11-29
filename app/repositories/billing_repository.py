import sqlite3
from app.models.bill import Bill


class BillingRepository:
    def __init__(self, db_path="clinic.db"):
        self.conn = sqlite3.connect(db_path,check_same_thread=False)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS bills ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "appointment_id INTEGER NOT NULL, amount REAL NOT NULL, "
            "status TEXT NOT NULL, method TEXT)"
        )
        self.conn.commit()

    def add(self, bill: Bill) -> Bill:
        cur = self.conn.execute(
            "INSERT INTO bills (appointment_id, amount, status, method) "
            "VALUES (?, ?, ?, ?)",
            (bill.appointment_id, bill.amount, bill.status, bill.method),
        )
        self.conn.commit()
        bill.id = cur.lastrowid
        return bill

    def get(self, bill_id):
        r = self.conn.execute(
            "SELECT id, appointment_id, amount, status, method "
            "FROM bills WHERE id = ?",
            (bill_id,),
        ).fetchone()
        if r is None:
            return None
        return Bill(id=r[0], appointment_id=r[1], amount=r[2], status=r[3], method=r[4])

    def mark_paid(self, bill_id, method):
        self.conn.execute(
            "UPDATE bills SET status = 'paid', method = ? WHERE id = ?",
            (method, bill_id),
        )
        self.conn.commit()