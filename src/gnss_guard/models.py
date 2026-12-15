from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass(frozen=True)
class Fix:
    timestamp: datetime
    latitude: float
    longitude: float
    altitude_m: Optional[float] = None
    speed_mps: Optional[float] = None
    satellites: Optional[int] = None
    hdop: Optional[float] = None

@dataclass(frozen=True)
class Detection:
    timestamp: datetime
    flagged: bool
    reasons: tuple[str, ...]
    derived_speed_mps: Optional[float]
    quality_ok: bool
