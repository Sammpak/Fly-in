import sys

from enum import Enum


# Condition are extra information
class Condition(Enum):
    MAX_LINK_CAPACITY = "max_link_capacity"
    COLOR = "color"
    MAX_DRONES = "max_drones"
    ZONE = "zone"


class Location:
    name: str
    coords: tuple[int, int]
    loc_type: str
    zone: str = "normal"
    color: str = "white"
    max_drones: int = 1


class Connection:
    def __init__(self, coords: tuple[str, str], max_link_capacity: int = 0) -> None:
        self.coords = coords
        self.max_link_capacity = max_link_capacity

    def get_coords(self) -> tuple[str, str]:
        return self.coords

    def get_max_link_capacity(self) -> int:
        return self.max_link_capacity


def fetch_data(filename: str):
    nbr_drone: int = 0
    connections: list[Connection] = []
    locations: list[Location] = []
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue

                # only drone, no edge case
                elif "nb_drones" in line:
                    _, drone_count = line.split(':')
                    nbr_drone = int(drone_count)


                # only one possile extra value for max_link_capacity
                elif "connection" in line:
                    _, conn_data = line.strip().split(':', 1)
                    conn = conn_data.split()

                    if len(conn) not in (1, 2):
                        raise Exception("Connection should only have 1 extra value: max_link_capacitor")

                    loc = conn[0].split('-')
                    value = 0

                    if len(conn) == 2:
                        link_capacity, raw_val = conn[1].strip("[]").split('=', 1)
                        if Condition.MAX_LINK_CAPACITY.value != link_capacity:
                            raise Exception(f"Connection extra value should only be link_capacity not {link_capacity}")
                        value = int(raw_val)
                    connections.append(Connection((loc[0], loc[1]), value))
                else:
                    pass
                    #todo safdly
    
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except ValueError as e:
        print(f"Error parsing line '{line}': {e}")
    except Exception as e:
        print(f"Error parsing line '{line}': {e}")
    return nbr_drone, locations, connections






if __name__ == "__main__":
    argv: list[str] = sys.argv
    # fetch data
    try:
        nbr_drone, location, connections = fetch_data(argv[1])
        print(f"Nbr of drone: {nbr_drone}")
        for conn in connections:
            print(f"{conn.get_coords()}, {conn.get_max_link_capacity()}")


    except Exception as e:
        print(f"An error occured: {e}")
