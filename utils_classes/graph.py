# name : link a, link b
from .connection import Connection
from .location import Location


class Graph:
    def __init__(self) -> None:
        self.neighbors: dict[Location, list[Location]] = {}

    def link_neighbor(self, connections: list[Connection],
                      locations: list[Location]) -> None:
        print(" \n start graph \n")

        for loc in locations:
            self.neighbors[loc] = []

        # dict with name as str: object
        loc_by_name: dict[str, Location] = {loc.get_name(): loc for loc in
                                            locations}

        for con in connections:
            con_1, con_2 = con.get_links()
            if con_1 not in loc_by_name or con_2 not in loc_by_name:
                raise ValueError(f"zone inconnue dans {con_1}-{con_2}")
            zone_1: Location = loc_by_name[con_1]
            zone_2: Location = loc_by_name[con_2]

            self.neighbors[zone_1].append(zone_2)
            self.neighbors[zone_2].append(zone_1)

    def get_neighbor(self) -> dict[Location, list[Location]]:
        return self.neighbors
