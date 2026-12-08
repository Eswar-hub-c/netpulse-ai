import pytest

from netpulse_ai.simulator.models import (
    DeviceType,
    NetworkDevice,
)
from netpulse_ai.simulator.topology import NetworkTopology


@pytest.fixture
def topology():
    """Create a sample network topology."""
    network = NetworkTopology()

    devices = [
        NetworkDevice(
            device_id="R1",
            name="Core Router",
            device_type=DeviceType.CORE_ROUTER,
            location="Data Center",
        ),
        NetworkDevice(
            device_id="S1",
            name="Aggregation Switch",
            device_type=DeviceType.AGGREGATION_SWITCH,
            location="Building A",
        ),
        NetworkDevice(
            device_id="S2",
            name="Access Switch",
            device_type=DeviceType.ACCESS_SWITCH,
            location="Building B",
        ),
        NetworkDevice(
            device_id="S3",
            name="Access Switch 2",
            device_type=DeviceType.ACCESS_SWITCH,
            location="Building C",
        ),
    ]

    for device in devices:
        network.add_device(device)

    network.add_link("R1", "S1")
    network.add_link("S1", "S2")
    network.add_link("S1", "S3")

    return network


def test_add_device(topology):
    """Verify that devices are registered."""
    assert len(topology.devices) == 4
    assert topology.get_device("R1").name == "Core Router"


def test_reject_duplicate_device(topology):
    """Reject devices with duplicate IDs."""
    duplicate = NetworkDevice(
        device_id="R1",
        name="Duplicate Router",
        device_type=DeviceType.CORE_ROUTER,
        location="Building D",
    )

    with pytest.raises(ValueError, match="Device already exists"):
        topology.add_device(duplicate)


def test_add_valid_connection(topology):
    """Verify directed connections."""
    assert ("R1", "S1") in topology.links
    assert ("S1", "S2") in topology.links


def test_reject_invalid_link(topology):
    """Reject connections involving unknown devices."""
    with pytest.raises(ValueError, match="Unknown downstream device"):
        topology.add_link("R1", "UNKNOWN")


def test_reject_self_connection(topology):
    """Reject connections from a device to itself."""
    with pytest.raises(ValueError, match="cannot connect to itself"):
        topology.add_link("R1", "R1")


def test_reject_duplicate_link(topology):
    """Reject an existing connection."""
    with pytest.raises(ValueError, match="Link already exists"):
        topology.add_link("R1", "S1")


def test_upstream_traversal(topology):
    """Return all upstream devices."""
    upstream = topology.get_upstream_devices("S2")

    upstream_ids = {device.device_id for device in upstream}

    assert upstream_ids == {"R1", "S1"}


def test_downstream_traversal(topology):
    """Return all downstream devices."""
    downstream = topology.get_downstream_devices("R1")

    downstream_ids = {device.device_id for device in downstream}

    assert downstream_ids == {"S1", "S2", "S3"}


def test_reject_cycle(topology):
    """Reject a connection that creates a cycle."""
    with pytest.raises(ValueError, match="create a cycle"):
        topology.add_link("S2", "R1")


def test_reject_unknown_device_lookup(topology):
    """Reject lookup of an unknown device."""
    with pytest.raises(KeyError, match="Unknown device"):
        topology.get_device("UNKNOWN")


def test_multiple_upstream_devices(topology):
    """Support multiple upstream devices."""
    second_router = NetworkDevice(
        device_id="R2",
        name="Second Core Router",
        device_type=DeviceType.CORE_ROUTER,
        location="Data Center 2",
    )

    topology.add_device(second_router)
    topology.add_link("R2", "S2")

    upstream = topology.get_upstream_devices("S2")

    upstream_ids = {device.device_id for device in upstream}

    assert upstream_ids == {"R1", "R2", "S1"}


def test_disconnected_device(topology):
    """Handle devices without network connections."""
    isolated = NetworkDevice(
        device_id="D1",
        name="Isolated Device",
        device_type=DeviceType.ACCESS_SWITCH,
        location="Building D",
    )

    topology.add_device(isolated)

    assert topology.get_upstream_devices("D1") == ()
    assert topology.get_downstream_devices("D1") == ()


def test_downstream_traversal_order(topology):
    """Verify breadth-first traversal order."""
    downstream = topology.get_downstream_devices("R1")

    downstream_ids = [device.device_id for device in downstream]

    assert downstream_ids == ["S1", "S2", "S3"]


def test_reject_invalid_upstream_device(topology):
    """Reject connections with unknown upstream devices."""
    with pytest.raises(ValueError, match="Unknown upstream device"):
        topology.add_link("UNKNOWN", "S1")
