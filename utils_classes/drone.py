# nb_drone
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
