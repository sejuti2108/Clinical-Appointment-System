from dataclasses import dataclass
from typing import Optional


@dataclass
class Appointment:
    patient_id: int
    doctor_id: int
    slot: str
    status: str = "booked"
    id: Optional[int] = None