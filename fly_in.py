import sys
from utils_classes import Connection, Drone_Parser, Connection_parser, Location, Location_parser


def read_file(file_name: str):
    drone_parser = Drone_Parser()
    connection_parser: list[Connection] = Connection_parser()
    location_parser: list[Location] = Location_parser()

    with open(file_name, "r") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            elif line.startswith("nb_drones"):
                drone_parser.parse_line(line)
            elif line.startswith("connection"):
                connection_parser.parse_line(line)
            elif line.startswith("hub"):
                location_parser.parse_line(line)

    print(f"Drones loaded: {drone_parser.get_nbr_drone()}")

    for conn in connection_parser.connections:
        print(f"{conn.get_links()}, {conn.get_max_link_capacity()}")

    for loc in location_parser.locations:
        print(f"{loc.get_name()}, {loc.get_coords()}, {loc.get_zone()},"
              f"{loc.get_color()}, {loc.get_max_drones()}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <file_name>")
        sys.exit(1)

    try:
        read_file(sys.argv[1])
    except Exception as e:
        print(f"An error occurred: {e}")
