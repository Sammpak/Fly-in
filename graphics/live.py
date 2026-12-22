from utils_classes import Drone, Connection_parser, Location_parser, Location
from .shape import draw_shape, draw_name, draw_drone, draw_line
from .enum_helper import Color, Shape
import pygame


def generate_base_board():
    pygame.init()
    window = pygame.display.set_mode((3000, 1000))
    window.fill(Color.GREY.value)
    return window


def init_board(list_drone: list[Drone],
               graph: dict[Location, list[Location]]) -> None:
    # generated base board
    window = generate_base_board()

    # init location
    for loc, _ in graph.items():
        color_up: str = loc.get_color().upper()
        draw_shape(window, Shape.CUBE, color_up, loc.get_coords())
        draw_name(window, loc.get_coords(), loc.get_name())

    # init link
    for loc, link in graph.items():
        for loc_linked in link:
            draw_line(window, loc.get_coords(), loc_linked.get_coords())

    # drone
    for drone in list_drone:
        draw_drone(window, drone.get_coord())

    # display

    pygame.display.update()
    # loop game
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    pygame.quit()
