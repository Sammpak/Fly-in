from .condition import Condition


class Location:
    def __init__(self, name: str, coords: tuple[int, int],
                 zone: str = "normal", color: str = "white",
                 max_drones: int = 1) -> None:
        self._name = name
        self._coords = coords
        self._zone = zone
        self._color = color
        self._max_drones = max_drones
        self._drone_at_pose = 0

    def get_name(self) -> str:
        return self._name

    def get_coords(self) -> tuple[int, int]:
        return self._coords

    def get_zone(self) -> str:
        return self._zone

    def get_color(self) -> str:
        return self._color

    def get_max_drones(self) -> int:
        return self._max_drones

    def get_zone_value(self) -> int:
        if self.get_zone() == "normal" or self.get_zone() == "priority":
            return 1
        elif self.get_zone() == "restricted":
            return 2
        elif self.get_zone() == "blocked":
            return 100000
        else:
            raise Exception("Error priority")

    def add_drone_to_loc(self) -> None:
        self._drone_at_pose += 1

    def remove_drone_from_loc(self) -> None:
        self._drone_at_pose -= 1

    def nbr_drone_at_pose(self) -> int:
        return self._drone_at_pose

    def can_drone_enter(self) -> bool:
#        if self._drone_at_pose >= self._max_drones:
#            return False
#        return True
        return True

    def is_loc_end(self) -> bool:
        if self.get_name == "goal":
            return True
        return False


class Location_parser():
    def __init__(self) -> None:
        self.locations: list[Location] = []

    def _check_name(self, name: str) -> None:
        if "-" in name:
            raise ValueError(f"tiret interdit dans le nom: {name}")
        for location in self.locations:
            if location.get_name() == name:
                raise ValueError(f"nom déjà utilisé: {name}")

    def parse_line(self, line: str) -> Location:
        hub, data = line.split(":", 1)
        # name, coord
        parts = data.split(maxsplit=3)
        if len(parts) < 3:
            raise ValueError("attendu: nom x y [options]")

        name = parts[0]
        self._check_name(name)

        coords = (int(parts[1]), int(parts[2]))
        zone, color, max_drones = "normal", "white", 1

        if len(parts) == 4:
            if not (parts[3].startswith("[") and parts[3].endswith("]")):
                raise ValueError("les options doivent être entre []")

            for option in parts[3][1:-1].split():
                key, value = option.split("=", 1)
                # color
                if key == Condition.COLOR.value:
                    color = value
                # zone
                elif key == Condition.ZONE.value:
                    if value not in ("normal", "blocked",
                                     "restricted", "priority"):
                        raise ValueError(f"type de zone invalide: {value}")
                    zone = value
                # max drone
                elif key == Condition.MAX_DRONES.value:
                    if hub == "hub":
                        max_drones = int(value)
                        if max_drones <= 0:
                            raise ValueError("la capacité doit être positive")
                else:
                    raise ValueError(f"option inconnue: {key}")

        location = Location(name, coords, zone, color, max_drones)
        self.locations.append(location)
        return location

    def show_loc(self) -> None:
        for loc in self.locations:
            print(f" {loc.get_name()}, {loc.get_coords()}, {loc.get_zone()},"
                  f" {loc.get_color()}, {loc.get_max_drones()}")
