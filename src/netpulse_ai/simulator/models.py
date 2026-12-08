import math
from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class DeviceType(str, Enum):
    CORE_ROUTER = "core_router"
    AGGREGATION_SWITCH = "aggregation_switch"
    ACCESS_SWITCH = "access_switch"
    FIREWALL = "firewall"
    BASE_STATION_GATEWAY = "base_station_gateway"


class DeviceStatus(str, Enum):
    UP = "up"
    DEGRADED = "degraded"
    DOWN = "down"


class InterfaceStatus(str, Enum):
    UP = "up"
    DOWN = "down"


@dataclass
class NetworkDevice:
    device_id: str
    name: str
    device_type: DeviceType
    location: str
    status: DeviceStatus = DeviceStatus.UP


@dataclass(frozen=True)
class TelemetrySample:
    event_id: str
    device_id: str
    timestamp: datetime

    cpu_percent: float
    memory_percent: float
    latency_ms: float
    packet_loss_percent: float
    bandwidth_utilization_percent: float
    temperature_c: float

    interface_status: InterfaceStatus
    scenario_id: str | None = None

    def __post_init__(self):
        if not self.event_id.strip() or not self.device_id.strip():
            raise ValueError("Event ID and device ID are required")

        if self.timestamp.tzinfo is None or self.timestamp.utcoffset() is None:
            raise ValueError("Timestamp must include timezone information")

        percentage_metrics = {
            "cpu_percent": self.cpu_percent,
            "memory_percent": self.memory_percent,
            "packet_loss_percent": self.packet_loss_percent,
            "bandwidth_utilization_percent": self.bandwidth_utilization_percent,
        }

        for metric, value in percentage_metrics.items():
            if not math.isfinite(value) or not 0 <= value <= 100:
                raise ValueError(f"{metric} must be a finite value between 0 and 100")

        if not math.isfinite(self.latency_ms) or self.latency_ms < 0:
            raise ValueError("Latency must be finite and non-negative")

        if not math.isfinite(self.temperature_c):
            raise ValueError("Temperature must be finite")
