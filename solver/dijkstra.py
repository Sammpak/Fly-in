from utils_classes import Location


def solve(graph:  dict[Location, list[Location]], start: tuple[int, int]):
    print("solving with dijkstra")
    print(f"start loc {start}")

    # get start node TEMP
    start_node = next(node for node in graph if node._coords == start)
    dist: dict[Location, float] = {node: float('inf') for node in graph}
    dist[start_node] = 0

    # for each node, find lower neighboor, then add to dist
    for node, list_path in graph.items():
        lowest_path: Location = list_path[0]
        for neighboor in list_path:
            if neighboor.get_max_drones() < lowest_path.get_max_drones():
                lowest_path == neighboor
        dist[node] = lowest_path.get_max_drones()

    print("lowest path")
    for i, v in dist.items():
        print(f"{i.get_name()} : {v}")
