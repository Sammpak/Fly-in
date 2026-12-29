# nb_drone
from utils_classes import Location
class Drone():
    def __init__(self, coord: tuple[int, int], nbr: int) -> None:
        self._coord: tuple[int, int] = coord
        self._nbr: int = nbr
        self._index = 0

    def get_coord(self) -> tuple[int, int]:
        return self._coord

    def get_nbr(self) -> int:
        return self._nbr

    def set_coord(self, new_coord: tuple[int, int]) -> None:
        self._coord = new_coord

    def move(self, path: list[Location]) -> None:
        self._index += 1
        self.set_coord(path[self._index].get_coords())

    def get_index(self) -> int:
        return self._index

    def has_arrived(self, path: list[Location]) -> bool:
        len_path: int = len(path) - 1
        if self.get_coord() == path[len_path].get_coords():
            return True
        else:
            return False


class Drone_Parser():
    def __init__(self) -> None:
        self._nbr_drone = 0

    def parse_line(self, line: str) -> None:
        try:
            if line.startswith("nb_drones"):
                _, drone_count = line.split(':')
                self._nbr_drone = int(drone_count)
        except ValueError as e:
            print(f"Error in Drone parser : {e}")

    def get_nbr_drone(self) -> int:
        return self._nbr_drone

    def get_drone(self, start_coord: tuple[int, int]) -> list[Drone]:
        return [Drone(start_coord, i) for i in range(0, self.get_nbr_drone())]
