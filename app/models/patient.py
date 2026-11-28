from dataclasses import dataclass
from typing import Optional


@dataclass
class Patient:
    name: str
    phone: str
    id: Optional[int] = None