from dataclasses import dataclass, field
import random
import time


@dataclass
class IrrigationZone:
    id: int
    enabled: bool = True
    active: bool = False


@dataclass
class DeviceState:
    firmware: str = "0.1.0"
    serial: str = "AGH-0001"
    model: str = "AgHoney-IR1"

    temperature: float = 27.4
    soil_moisture: float = 42.1
    rainfall: float = 0.0

    uptime_start: float = field(default_factory=time.time)

    zones: list[IrrigationZone] = field(
        default_factory=lambda: [
            IrrigationZone(1),
            IrrigationZone(2),
            IrrigationZone(3),
            IrrigationZone(4),
        ]
    )
    device_id: str = "aghoney-84fce6368be0"

    mac: str = "84FCE6368BE0"

    model: str = "S3XT-0S"

    generation: int = 3

    firmware_id: str = "20260821-001"

    version: str = "0.3.0"

    application: str = "XT1"

    authentication_enabled: bool = False

    authentication_domain: str | None = None

    discoverable: bool = True

    @property
    def uptime(self):
        return int(time.time() - self.uptime_start)

    def tick(self):
        """Small random environmental changes."""

        self.temperature += random.uniform(-0.15, 0.15)

        self.soil_moisture -= random.uniform(0.01, 0.05)

        if any(z.active for z in self.zones):
            self.soil_moisture += 0.15

        self.soil_moisture = max(0, min(100, self.soil_moisture))



