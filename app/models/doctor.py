from dataclasses import dataclass
from typing import Optional


@dataclass
class Doctor:
    name: str
    specialty: str
    availability: str
    id: Optional[int] = None