import random
from datetime import UTC, datetime

from netpulse_ai.simulator.models import (
    DeviceStatus,
    InterfaceStatus,
    NetworkDevice,
    TelemetrySample,
)


class TelemetryEngine:
    """Generate synthetic normal telemetry for network devices."""

    def __init__(self, seed: int | None = None) -> None:
        self._random = random.Random(seed)

    def generate_sample(
        self,
        device: NetworkDevice,
    ) -> TelemetrySample:
        """Generate one telemetry sample for a network device."""

        if device.status == DeviceStatus.DOWN:
            interface_status = InterfaceStatus.DOWN
            cpu = 0.0
            memory = 0.0
            latency = 0.0
            packet_loss = 100.0
            bandwidth = 0.0
            temperature = 35.0

        else:
            interface_status = InterfaceStatus.UP
            cpu = self._random.uniform(20.0, 50.0)
            memory = self._random.uniform(30.0, 65.0)
            latency = self._random.uniform(5.0, 30.0)
            packet_loss = self._random.uniform(0.0, 0.5)
            bandwidth = self._random.uniform(20.0, 70.0)
            temperature = self._random.uniform(35.0, 55.0)

        return TelemetrySample(
            event_id=f"EVT-{self._random.getrandbits(64):016X}",
            device_id=device.device_id,
            timestamp=datetime.now(UTC),
            cpu_percent=cpu,
            memory_percent=memory,
            latency_ms=latency,
            packet_loss_percent=packet_loss,
            bandwidth_utilization_percent=bandwidth,
            temperature_c=temperature,
            interface_status=interface_status,
        )

    def generate_batch(
        self,
        devices: list[NetworkDevice],
    ) -> list[TelemetrySample]:
        """Generate one telemetry sample for each device."""

        return [self.generate_sample(device) for device in devices]
