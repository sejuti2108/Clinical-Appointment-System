from dataclasses import dataclass
from typing import Optional


@dataclass
class Bill:
    appointment_id: int
    amount: float
    status: str = "unpaid"
    method: Optional[str] = None
    id: Optional[int] = None