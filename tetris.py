import numpy as np
import random
import time

# shape is a list of lists, each list is a row of the shape
BLOCK_SHAPES = [
    [[1, 1, 1, 1]], # I
    [[1, 1], [1, 1]], # O
    [[1, 1, 0], [0, 1, 1]], # Z
    [[0, 1, 1], [1, 1, 0]], # Zr
    [[1, 0], [1, 0], [1, 1]], # L
    [[0, 1], [0, 1], [1, 1]], # Lr
    [[1, 1, 1], [0, 1, 0]], # T
]

BLOCK_COLORS = {
    1: (255, 0, 0),
    2: (0, 255, 0),
    3: (0, 0, 255),
    4: (255, 255, 0),
    5: (255, 0, 255),
    6: (0, 255, 255),
    7: (165, 42, 42),
    8: (128, 128, 128),
}



class Block:
    def __init__(self, shape, color, board_width, board_height):
        self.shape: np.array = np.array(shape)
        self.color: int = color
        self.x: int = 0
        self.y: int = 0
        self.board_width: int = board_width
        self.board_height: int = board_height



    def rotate(self):
        self.shape = np.rot90(self.shape)

    def filled_cells(self):
        """Iterate over filled cells in the block shape, yielding (y, x) coordinates."""
        # for y, row in enumerate(self.shape):
        #     for x, cell in enumerate(row):
        #         if cell == 1:
        #             yield y, x, cell


        for (y, x), cell in np.ndenumerate(self.shape):
            if cell == 1:
                yield y, x, cell

class Tetris:

    def __init__(self, board_width = 10, board_height = 20):
        self.board_width = board_width
        self.board_height = board_height
        self.board = np.zeros((self.board_height, self.board_width))
        self.blocks = []
        self.current_block = None
        self.next_block = None
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.game_over = False
        self.game_started = False
        self.game_paused = False
        self.game_restarted = False
        self.last_time = time.time()
        self.current_block = None


        self.generate_block()

    def generate_block(self):
        print(f'generate block')
        self.current_block = Block(random.choice(BLOCK_SHAPES), random.choice(list(BLOCK_COLORS.keys())), self.board_width, self.board_height)
        print(f'shape: {self.current_block.shape}')

    def move_block(self, dx, dy):
        
        # if self.x + x < 0 or self.x + x >= self.board_width - 1 or \
        #    self.y + y < 0 or self.y + y >= self.board_height - 1:
        #     return False

        for y, x, cell in self.current_block.filled_cells():
            if self.current_block.x + x + dx < 0 or self.current_block.x + x + dx >= self.board_width or \
               self.current_block.y + y + dy < 0 or self.current_block.y + y + dy >= self.board_height or \
               self.board[self.current_block.y + y + dy][self.current_block.x + x + dx] != 0:
                return False

        self.current_block.x += dx
        self.current_block.y += dy
        return True

    def rotate_block(self):
        self.current_block.rotate()




    def step(self, game_speed):

        # move the block down by 1 unit
        if time.time() - self.last_time >= game_speed:
            self.move_block(0, 1)
            self.last_time = time.time()


        self.check_collision()
        self.check_lines()


    def check_collision(self):
        '''
        check if the block is colliding with the board
        '''
        for y, x, cell in self.current_block.filled_cells():
            if self.current_block.y + y >= self.board_height - 1 or \
               self.board[self.current_block.y + y + 1][self.current_block.x + x] != 0:
               
                self.place_block()
                print(f'collision detected')
                return


    def check_lines(self):
        '''
        check if there are any lines that are full
        '''
        for y in range(self.board_height):
            if all(self.board[y] != 0):
                self.clear_line(y)
                self.shift_lines(y)

                return True
        return False


    def shift_lines(self, y):
        '''
        shift the lines above the given y index down by 1
        '''
        # Shift all lines above y down by 1, then add empty line at top
        print(f'shift lines: {y}')
        self.board[1:y+1] = self.board[0:y]
        self.board[0] = np.zeros(self.board_width)

        
    def clear_line(self, y):
        '''
        clear the line at the given y index
        '''
        self.board[y] = np.zeros(self.board_width)
        self.lines_cleared += 1
        self.score += 100 * (self.level + 1)
        self.level = self.lines_cleared // 10 + 1
        # self.generate_block()


    def place_block(self):
        '''
        place the block on the board
        '''
        print(f'place block: {self.current_block.x}, {self.current_block.y}')
        for y, x, cell in self.current_block.filled_cells():
            self.board[self.current_block.y + y][self.current_block.x + x] = self.current_block.color

        self.generate_block()