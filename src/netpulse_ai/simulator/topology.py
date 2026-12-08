from collections import deque

from netpulse_ai.simulator.models import NetworkDevice


class NetworkTopology:
    """Manage a directed network topology."""

    def __init__(self) -> None:
        self._devices: dict[str, NetworkDevice] = {}
        self._upstream: dict[str, list[str]] = {}
        self._downstream: dict[str, list[str]] = {}

    @property
    def devices(self) -> tuple[NetworkDevice, ...]:
        """Return all registered devices."""
        return tuple(self._devices.values())

    @property
    def links(self) -> tuple[tuple[str, str], ...]:
        """Return all directed links as (upstream, downstream)."""
        return tuple(
            (source, target)
            for source, targets in self._downstream.items()
            for target in targets
        )

    def add_device(self, device: NetworkDevice) -> None:
        """Register a network device."""
        if not isinstance(device, NetworkDevice):
            raise TypeError("device must be a NetworkDevice instance")

        if not device.device_id.strip():
            raise ValueError("Device ID cannot be empty")

        if device.device_id in self._devices:
            raise ValueError(f"Device already exists: {device.device_id}")

        self._devices[device.device_id] = device
        self._upstream[device.device_id] = []
        self._downstream[device.device_id] = []

    def get_device(self, device_id: str) -> NetworkDevice:
        """Retrieve a registered device by ID."""
        if device_id not in self._devices:
            raise KeyError(f"Unknown device: {device_id}")

        return self._devices[device_id]

    def add_link(
        self,
        upstream_device_id: str,
        downstream_device_id: str,
    ) -> None:
        """Create a directed connection between two devices."""

        if upstream_device_id not in self._devices:
            raise ValueError(f"Unknown upstream device: {upstream_device_id}")

        if downstream_device_id not in self._devices:
            raise ValueError(f"Unknown downstream device: {downstream_device_id}")

        if upstream_device_id == downstream_device_id:
            raise ValueError("A device cannot connect to itself")

        if downstream_device_id in self._downstream[upstream_device_id]:
            raise ValueError(
                f"Link already exists: {upstream_device_id} -> {downstream_device_id}"
            )

        if self._path_exists(
            downstream_device_id,
            upstream_device_id,
        ):
            raise ValueError("Link would create a cycle")

        self._downstream[upstream_device_id].append(downstream_device_id)
        self._upstream[downstream_device_id].append(upstream_device_id)

    def _path_exists(self, start: str, target: str) -> bool:
        """Check whether a directed path exists between two devices."""
        visited: set[str] = set()
        queue = deque([start])

        while queue:
            current = queue.popleft()

            if current == target:
                return True

            if current in visited:
                continue

            visited.add(current)
            queue.extend(self._downstream[current])

        return False

    def get_upstream_devices(
        self,
        device_id: str,
    ) -> tuple[NetworkDevice, ...]:
        """Return all upstream ancestors of a device."""
        self.get_device(device_id)

        visited: set[str] = set()
        queue = deque(self._upstream[device_id])
        result: list[NetworkDevice] = []

        while queue:
            current = queue.popleft()

            if current in visited:
                continue

            visited.add(current)
            result.append(self._devices[current])
            queue.extend(self._upstream[current])

        return tuple(result)

    def get_downstream_devices(
        self,
        device_id: str,
    ) -> tuple[NetworkDevice, ...]:
        """Return all downstream descendants of a device."""
        self.get_device(device_id)

        visited: set[str] = set()
        queue = deque(self._downstream[device_id])
        result: list[NetworkDevice] = []

        while queue:
            current = queue.popleft()

            if current in visited:
                continue

            visited.add(current)
            result.append(self._devices[current])
            queue.extend(self._downstream[current])

        return tuple(result)
