import sys
from utils_classes import Connection, Drone_Parser, Connection_parser, Location, Location_parser
from utils_classes import Graph, Drone
from graphics import Show_Board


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
            elif line.startswith(("hub:", "start_hub:", "end_hub:")):
                location_parser.parse_line(line)

    print(f"Drones loaded: {drone_parser.get_nbr_drone()}")

    connection_parser.show_con()
    location_parser.show_loc()

    # link neightboor
    graph = Graph()
    graph.link_neighbor(connection_parser.connections, location_parser.locations)

    # create drone obj who start at start
    list_drone: list[Drone] = drone_parser.get_drone((0, 0))
    for drone in list_drone:
        print(f"drone : {drone.get_nbr()}, {drone.get_coord()}")

    # start algo pro max
    # find all path
    # find shortest path
    Show_Board(graph.get_neighbor(), list_drone)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <file_name>")
        sys.exit(1)

    try:
        read_file(sys.argv[1])




        
    except Exception as e:
        print(f"An error occurred: {e}")
