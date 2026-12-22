# start-gate_hell1
# extra value only [max_link_capacity=1]
from .condition import Condition


class Connection:
    def __init__(self, link: tuple[str, str], max_link_capacity: int) -> None:
        self._link = link
        self._max_link_capacity = max_link_capacity

    def get_links(self) -> tuple[str, str]:
        return self._link

    def get_max_link_capacity(self) -> int:
        return self._max_link_capacity


class Connection_parser():
    def __init__(self) -> None:
        self.connections: list[Connection] = []

    def parse_line(self, line: str) -> None:
        parts = line.split(":", 1)[1].split()
        if len(parts) not in (1, 2):
            raise ValueError("attendu: zone1-zone2 [max_link_capacity=N]")

        zone1, zone2 = parts[0].split("-")

        capacity = 1
        if len(parts) == 2:
            if not (parts[1].startswith("[") and parts[1].endswith("]")):
                raise ValueError("les options doivent être entre []")
            key, value = parts[1][1:-1].split("=", 1)
            if key != Condition.MAX_LINK_CAPACITY.value:
                raise ValueError(f"option inconnue: {key}")
            capacity = int(value)
            if capacity <= 0:
                raise ValueError("la capacité doit être positive")

        self.connections.append(Connection((zone1, zone2), capacity))

    def show_con(self) -> None:
        for conn in self.connections:
            print(f" {conn.get_links()}, {conn.get_max_link_capacity()}")
