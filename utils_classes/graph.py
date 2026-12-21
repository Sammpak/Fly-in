# name : link a, link b
from .connection import Connection


class Graph:
    def __init__(self) -> None:
        self.neighbors: dict[str, list[str]] = {}

    def link_neighbor(self, conn: Connection) -> None:
        links = conn.get_links()
        links = [links]
        for link_a, link_b in links:
            if link_a not in self.neighbors:
                self.neighbors[link_a] = []
            self.neighbors[link_a].append(link_b)

    def show_graph(self):
        for key, value in self.neighbors.items():
            print(f" {key}, {value}")
