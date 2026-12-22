from enum import Enum


class Shape(Enum):
    CUBE = "cube"
    CIRCLE = "circle"
    LINE = "line"


class Color(Enum):
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    PURPLE = (128, 0, 128)
    BROWN = (165, 42, 42)
    ORANGE = (255, 165, 0)
    MAROON = (128, 0, 0)
    GOLD = (255, 215, 0)
    DARKRED = (139, 0, 0)
    VIOLET = (238, 130, 238)
    CRIMSON = (220, 20, 60)
    RAINBOW = (255, 105, 180)
    GREY = (128, 128, 128)
