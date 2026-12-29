from utils_classes import Location
import heapq

def solve(graph:  dict[Location, list[Location]], start: tuple[int, int]):
    print("solving with dijkstra")
    print(f"start loc {start}")


    # this is temp
    start_node = next(node for node in graph if node._coords == start)
    goal = (3, 0)
    goal_node = next(node for node in graph if node.get_coords() == goal)

    # carnet de note maomao
    dist: dict[Location, float] = {node: float('inf') for node in graph}
    dist[start_node] = 0
    visited: set[Location] = set()
    #normal: 1, priority: 1, restricted: 2, blocked: BLOCKED
    # only start in it
    # 1:    distance depuis start, 2: zone coord, 3 voisin

    queue: list[tuple[float, tuple[int, int], Location]] = [(0, start, start_node)]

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
    path = [goal_node]
    while path[-1] in previous:
        path.append(previous[path[-1]])
    path.reverse()

    print("soluce")
    for p in path:
        print(p.get_name())