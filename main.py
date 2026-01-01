import pygame
from tetris import Tetris
from pygame_ui import PygameUI


BOARD_WIDTH = 10
BOARD_HEIGHT = 15
BLOCK_SIZE = 30
FONT_SIZE = 36
FPS = 60
GAME_SPEED = 1 # seconds

if __name__ == "__main__":

    tetris = Tetris(BOARD_WIDTH, BOARD_HEIGHT)

    ui = PygameUI(
        tetris=tetris,
        block_size=BLOCK_SIZE,
        font_size=FONT_SIZE,
        fps=FPS,
        game_speed=GAME_SPEED,
        )

    ui.run()