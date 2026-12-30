import sys
from utils_classes import Connection, Connection_parser
from utils_classes import Drone, Drone_Parser, Drone_Manager
from utils_classes import Location, Location_parser
from utils_classes import Graph
from graphics import live
from solver import solve
import time


def run(
    list_drone: list[Drone],
    graph: dict[Location, list[Location]],
    start_node: Location,
    end_node: Location,
) -> None:
    best_path = solve(graph, start_node, end_node)
    print("best path OK")
    d_manager = Drone_Manager(list_drone, best_path)
    print("D manager ok")

    while d_manager._drones:
        #test
        print("turn")
        current_drone: Drone = d_manager.get_current_drone()
        current_drone_loc: Location = d_manager.get_drone_loc(current_drone)

        print(f"- Currently moving: {current_drone.get_nbr()}")
        print(f"- Drone current pos: {current_drone_loc.get_coords()}")

        # Find where the drone currently is on the path
        current_idx = d_manager._path.index(current_drone_loc)

        # Check if there is a next step available
        if current_idx + 1 < len(d_manager._path):
            next_loc = d_manager._path[current_idx + 1]

            if next_loc.can_drone_enter():
                print("- Drone can move")
                d_manager.move_drone(
                    current_drone, next_loc, current_drone_loc, end_node
                )
                print("Drone did something")
            else:
                print("- Path blocked, waiting...")
                d_manager.next_drone()

        print("move done")
        time.sleep(1)


        







def read_file(file_name: str):
    drone_parser = Drone_Parser()
    connection_parser: list[Connection] = Connection_parser()
    location_parser: list[Location] = Location_parser()
    start_node: Location
    end_node: Location
    
    with open(file_name, "r") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            elif line.startswith("nb_drones"):
                drone_parser.parse_line(line)
            elif line.startswith("connection"):
                connection_parser.parse_line(line)
            elif line.startswith("hub:"):
                location_parser.parse_line(line)
            elif line.startswith("start_hub:"):
                start_node = location_parser.parse_line(line)
            elif line.startswith( "end_hub:"):
                end_node = location_parser.parse_line(line)


    list_drone: list[Drone] = drone_parser.get_drone((0, 0))
    # link neightboor
    graph = Graph()
    graph.link_neighbor(connection_parser.connections,
                        location_parser.locations)

    return (start_node,
            end_node,
            list_drone,
            connection_parser,
            location_parser,
            graph.get_neighbor())


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <file_name>")
        sys.exit(1)

    try:
        list_drone: list[Drone]
        connection_parser: Connection_parser
        location_parser: Location_parser
        graph: dict[Location, list[Location]]

        start_node, end_node, list_drone, connection_parser, location_parser, graph = read_file(sys.argv[1])

        print("List connection :")
        for con in connection_parser.connections:
            print(f" {con.get_links()} - Capacity:"
                  f"{con.get_max_link_capacity()}")

        print("\nList location :")
        for loc in location_parser.locations:
            print(f" {loc.get_name()} | {loc.get_color()} |"
                  f"{loc.get_coords()}")

        print("\nNbr Drone:")
        print(f" {len(list_drone)}")

        print("\nLink :")
        for key, value in graph.items():
            print(f"{key.get_name()}")
            for v in value:
                print(f"- {v.get_name()}")

        #live.init_board(list_drone, graph)

        # algo testing
        #for i in range(0, 10):
        #    list_drone[0].set_coord((i, 0))
        #    live.init_board(list_drone, graph)


        best_path = solve(graph, start_node, end_node)
        print(" \n soluce")
        for p in best_path:
            print(p.get_name())


        # simulate move:
        print("\n \n  Simulate move")


        # foreach turn, move 1 drone, then go to next drone

        run(list_drone, graph, start_node, end_node)



    except Exception as e:
        print(f"An error occurred: {e}")
    except (KeyboardInterrupt, EOFError) as e:
        print(f"An error occurred: {e}")
