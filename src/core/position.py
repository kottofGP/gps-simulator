from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class Position:
    latitude: float
    longitude: float
    speed: float = 0.0
    heading: float = 0.0
    timestamp: datetime | None = None

    def __post_init__(self):
        if not -90.0 <= self.latitude <= 90.0:
            raise ValueError("latitude must be between -90 and 90")

        if not -180.0 <= self.longitude <= 180.0:
            raise ValueError("longitude must be between -180 and 180")

        if self.speed < 0:
            raise ValueError("speed cannot be negative")

        if not 0.0 <= self.heading <= 360.0:
            raise ValueError("heading must be between 0 and 360")

        if self.timestamp is None:
            object.__setattr__(
                self,
                "timestamp",
                datetime.now(timezone.utc),
            )
