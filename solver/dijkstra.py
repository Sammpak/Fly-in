from utils_classes import Location
import heapq

def solve(graph:  dict[Location, list[Location]], start_node: Location, end_node: Location):
    print("solving with dijkstra")
    print("start dans graph :", start_node in graph)
    print("end dans graph :", end_node in graph)

    # carnet de note maomao
    dist: dict[Location, float] = {node: float('inf') for node in graph}
    dist[start_node] = 0
    visited: set[Location] = set()
    #normal: 1, priority: 1, restricted: 2, blocked: BLOCKED
    # only start in it
    # 1:    distance depuis start, 2: zone coord, 3 voisin

    queue: list[tuple[float, tuple[int, int], Location]] = [(0, start_node.get_coords(), start_node)]

    previous: dict[Location, Location] = {}

    while queue:
        # get 3 value
        current_dist, _, node = heapq.heappop(queue)
        if node not in visited:
            visited.add(node)
            # check ces voisin
            for neighbor in graph[node]:
                if neighbor.get_zone() == "blocked":
                    continue
                new_dist = current_dist + neighbor.get_zone_value()
                if new_dist < dist[neighbor]:
                    previous[neighbor] = node
                    dist[neighbor] = new_dist
                    heapq.heappush(queue, (new_dist, neighbor.get_coords(), neighbor))

    # remonte le chemin
    path = [end_node]
    while path[-1] in previous:
        path.append(previous[path[-1]])
    path.reverse()

    print(" \n soluce")
    for p in path:
        print(p.get_name())

    return path