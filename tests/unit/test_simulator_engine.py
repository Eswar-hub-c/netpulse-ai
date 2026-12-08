from datetime import UTC

from netpulse_ai.simulator.engine import TelemetryEngine
from netpulse_ai.simulator.models import (
    DeviceStatus,
    DeviceType,
    InterfaceStatus,
    NetworkDevice,
)


def create_test_device(
    device_id: str = "RTR-001",
    status: DeviceStatus = DeviceStatus.UP,
) -> NetworkDevice:
    return NetworkDevice(
        device_id=device_id,
        name="Core Router 1",
        device_type=DeviceType.CORE_ROUTER,
        location="Bengaluru",
        status=status,
    )


def test_generate_normal_telemetry():
    engine = TelemetryEngine(seed=42)
    device = create_test_device()

    sample = engine.generate_sample(device)

    assert sample.device_id == device.device_id
    assert sample.interface_status == InterfaceStatus.UP
    assert 0 <= sample.cpu_percent <= 100
    assert 0 <= sample.memory_percent <= 100
    assert sample.latency_ms >= 0
    assert 0 <= sample.packet_loss_percent <= 100
    assert 0 <= sample.bandwidth_utilization_percent <= 100
    assert sample.timestamp.tzinfo is not None


def test_generate_reproducible_telemetry():
    device = create_test_device()

    engine_one = TelemetryEngine(seed=42)
    engine_two = TelemetryEngine(seed=42)

    sample_one = engine_one.generate_sample(device)
    sample_two = engine_two.generate_sample(device)

    assert sample_one.cpu_percent == sample_two.cpu_percent
    assert sample_one.memory_percent == sample_two.memory_percent
    assert sample_one.latency_ms == sample_two.latency_ms
    assert sample_one.packet_loss_percent == sample_two.packet_loss_percent
    assert (
        sample_one.bandwidth_utilization_percent
        == sample_two.bandwidth_utilization_percent
    )
    assert sample_one.temperature_c == sample_two.temperature_c


def test_generate_batch():
    engine = TelemetryEngine(seed=42)

    devices = [
        create_test_device("RTR-001"),
        create_test_device("SW-001"),
        create_test_device("SW-002"),
    ]

    samples = engine.generate_batch(devices)

    assert len(samples) == 3
    assert {sample.device_id for sample in samples} == {
        "RTR-001",
        "SW-001",
        "SW-002",
    }


def test_generate_down_device_telemetry():
    engine = TelemetryEngine(seed=42)
    device = create_test_device(status=DeviceStatus.DOWN)

    sample = engine.generate_sample(device)

    assert sample.interface_status == InterfaceStatus.DOWN
    assert sample.cpu_percent == 0.0
    assert sample.memory_percent == 0.0
    assert sample.packet_loss_percent == 100.0


def test_generated_timestamp_is_utc():
    engine = TelemetryEngine(seed=42)
    sample = engine.generate_sample(create_test_device())

    assert sample.timestamp.utcoffset().total_seconds() == 0
    assert sample.timestamp.tzinfo == UTC
