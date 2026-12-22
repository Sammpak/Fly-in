import pygame
from .shape import draw_shape, Shape, draw_line, Color, draw_name, draw_drone
from utils_classes import Graph
from utils_classes import Location
from utils_classes import Connection
from utils_classes import Drone

def init_board():
    pygame.init()
    window = pygame.display.set_mode((3000, 1000))
    window.fill(Color.GREY.value)
    return window


def Show_Board(graph: Graph, drone_list: list[Drone]):
    print(" \n Init board \n")
    window = init_board()

    print("Show CUBE")
    for loc, _ in graph.items():
        color_up: str = loc.get_color().upper()
        draw_shape(window, Shape.CUBE, color_up, loc.get_coords())
        draw_name(window, loc.get_coords(), loc.get_name())

    print("do link")
    for loc, link in graph.items():
        for loc_linked in link:
            draw_line(window, loc.get_coords(), loc_linked.get_coords())

    print("show drone")
    for drone in drone_list:
        draw_drone(window, drone.get_coord())



    pygame.display.update()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
    pygame.quit()
