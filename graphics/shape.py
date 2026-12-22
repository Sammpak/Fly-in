from .enum_helper import Shape, Color
import pygame


CUBE_SIZE = 100
GRID_SPACING = CUBE_SIZE * 2
BOARD_OFFSET = 500
TEXT_BOARD_OFSET = 500
DRONE_SIZE = 100


def draw_shape(window: pygame.Surface, shape: Shape, color: str,
               coord: tuple[int, int]) -> None:
    if shape == Shape.CUBE:
        # cube
        pygame.draw.rect(window, Color[color].value,
                         [coord[0] * GRID_SPACING + BOARD_OFFSET,
                          coord[1] * GRID_SPACING + BOARD_OFFSET,
                          CUBE_SIZE, CUBE_SIZE], 0)


def draw_line(window: pygame.Surface, coord_1: tuple[int, int],
              coord_2: tuple[int, int]) -> None:
    start_pos = [coord_1[0] * GRID_SPACING + (CUBE_SIZE / 2) + BOARD_OFFSET,
                 coord_1[1] * GRID_SPACING + (CUBE_SIZE / 2) + BOARD_OFFSET]

    end_pos = [coord_2[0] * GRID_SPACING + (CUBE_SIZE / 2) + BOARD_OFFSET,
               coord_2[1] * GRID_SPACING + (CUBE_SIZE / 2) + BOARD_OFFSET]
    pygame.draw.line(window, (0, 0, 0), start_pos, end_pos, 5)


def draw_name(window: pygame.Surface, coord:
              tuple[int, int], name: str) -> None:
    font = pygame.font.Font(None, 30)
    text_surface = font.render(name, True, Color.BLACK.value)
    window.blit(text_surface, (coord[0] * GRID_SPACING + TEXT_BOARD_OFSET,
                               coord[1] * GRID_SPACING + TEXT_BOARD_OFSET))


def draw_drone(window: pygame.Surface, coord: tuple[int, int]) -> None:
    drone_image = pygame.image.load('./graphics/image/drone.png')
    drone_image = pygame.transform.scale(drone_image, (DRONE_SIZE, DRONE_SIZE))
    window.blit(drone_image, (coord[0] * GRID_SPACING + BOARD_OFFSET,
                              coord[1] * GRID_SPACING + BOARD_OFFSET))
