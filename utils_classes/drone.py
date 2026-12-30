# nb_drone
from .location import Location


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


class Drone_Manager:
    def __init__(self, drones: list[Drone], path: list[Location]) -> None:
        self._drones = drones
        self._path = path
        self._current_index: int = 0

    def get_current_drone(self) -> Drone:
        self._current_index %= len(self._drones)
        return self._drones[self._current_index]


    def next_drone(self) -> None:
        if not self._drones:
            self._current_index = 0
            return
        self._current_index = (self._current_index + 1) % len(self._drones)

    # move, add count prev and next, switch next drone

    def move_drone(self, drone: Drone, new_loc: Location, current_drone_loc: Location, end_node: Location, ) -> None:
        print(f"# Moving {drone.get_index()} to {new_loc.get_coords()} from {current_drone_loc.get_coords()}")

        if drone not in self._drones:
            return

        if new_loc.can_drone_enter():
            drone.set_coord(new_loc.get_coords())
            new_loc.add_drone_to_loc()
            current_drone_loc.remove_drone_from_loc()
            # Use singular get_coord() for Drone
            print(f"drone moved to {drone.get_coord()}")


            # Remove drone from active list if it reached the destination
            if new_loc == end_node:
                print(f"Drone {drone.get_index()} arrived!")
                self._drones.remove(drone)
                if self._drones:
                    self._current_index %= len(self._drones)
            else:
                self.next_drone()


        



    def get_drone_loc(self, current_drone: Drone) -> Location | None:
        if current_drone not in self._drones:
            return None

        for loc in self._path:
            if loc.get_coords() == current_drone.get_coord():
                return loc
        return None

