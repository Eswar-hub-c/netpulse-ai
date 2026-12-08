from datetime import UTC, datetime

import pytest

from netpulse_ai.simulator.models import (
    DeviceType,
    InterfaceStatus,
    NetworkDevice,
    TelemetrySample,
)


def test_create_network_device():
    device = NetworkDevice(
        device_id="RTR-001",
        name="Core Router 1",
        device_type=DeviceType.CORE_ROUTER,
        location="Bengaluru",
    )

    assert device.device_id == "RTR-001"
    assert device.name == "Core Router 1"
    assert device.device_type == DeviceType.CORE_ROUTER
    assert device.status.value == "up"


def test_create_telemetry_sample():
    sample = TelemetrySample(
        event_id="EVT-001",
        device_id="RTR-001",
        timestamp=datetime.now(UTC),
        cpu_percent=35.0,
        memory_percent=42.0,
        latency_ms=15.0,
        packet_loss_percent=0.2,
        bandwidth_utilization_percent=60.0,
        temperature_c=45.0,
        interface_status=InterfaceStatus.UP,
    )

    assert sample.cpu_percent == 35.0
    assert sample.device_id == "RTR-001"
    assert sample.interface_status == InterfaceStatus.UP


def test_reject_invalid_cpu():
    with pytest.raises(ValueError):
        TelemetrySample(
            event_id="EVT-002",
            device_id="RTR-001",
            timestamp=datetime.now(UTC),
            cpu_percent=150.0,
            memory_percent=42.0,
            latency_ms=15.0,
            packet_loss_percent=0.2,
            bandwidth_utilization_percent=60.0,
            temperature_c=45.0,
            interface_status=InterfaceStatus.UP,
        )

def test_reject_negative_latency():
    with pytest.raises(ValueError):
        TelemetrySample(
            event_id="EVT-003",
            device_id="RTR-001",
            timestamp=datetime.now(UTC),
            cpu_percent=35.0,
            memory_percent=42.0,
            latency_ms=-5.0,
            packet_loss_percent=0.2,
            bandwidth_utilization_percent=60.0,
            temperature_c=45.0,
            interface_status=InterfaceStatus.UP,
        )


def test_reject_nan_cpu():
    with pytest.raises(ValueError):
        TelemetrySample(
            event_id="EVT-004",
            device_id="RTR-001",
            timestamp=datetime.now(UTC),
            cpu_percent=float("nan"),
            memory_percent=42.0,
            latency_ms=15.0,
            packet_loss_percent=0.2,
            bandwidth_utilization_percent=60.0,
            temperature_c=45.0,
            interface_status=InterfaceStatus.UP,
        )
