import pygame
from tetris import Tetris
from tetris import BLOCK_COLORS

class PygameUI:
    def __init__(
        self, 
        tetris: Tetris,
        block_size: int = 30,
        font_size: int = 36,
        fps: int = 60,
        game_speed: float = 1):

        self.tetris = tetris
        self.board_width = tetris.board_width
        self.board_height = tetris.board_height
        self.block_size = block_size
        self.font_size = font_size
        self.fps = fps
        self.game_speed = game_speed

        pygame.init()
        self.screen = pygame.display.set_mode((self.board_width * block_size, self.board_height * block_size))
        self.font = pygame.font.Font(None, font_size)


    def draw_text(self, text, x, y, color):
        text_surface = self.font.render(text, True, color)
        self.screen.blit(text_surface, (x, y))

    def draw_rect(self, x, y, width, height, color, filled=False):
        if filled:
            pygame.draw.rect(self.screen, color, (x, y, width, height))
        else:
            pygame.draw.rect(self.screen, color, (x, y, width, height), 1)


    def draw_board(self):
        for j in range(self.tetris.board.shape[0]):
            for i in range(self.tetris.board.shape[1]):
                if self.tetris.board[j][i] == 0:
                    self.draw_rect(i * self.block_size, j * self.block_size, self.block_size, self.block_size, 
                    (0, 0, 0))
                else:
                    self.draw_rect(i * self.block_size, j * self.block_size, self.block_size, self.block_size, 
                    BLOCK_COLORS[self.tetris.board[j][i]],
                    filled=True)

    def draw_block(self, block):
        '''
        block example: [[1, 1, 1, 1]] 
        '''

        for y, x, cell in block.filled_cells():
            self.draw_rect(
                block.x*self.block_size + x * self.block_size,
                block.y*self.block_size + y * self.block_size,
                self.block_size, 
                self.block_size, 
                BLOCK_COLORS[block.color],
                filled=True,
            )

    


    def event_handler(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.tetris.move_block(-1, 0)
                if event.key == pygame.K_RIGHT:
                    self.tetris.move_block(1, 0)
                if event.key == pygame.K_DOWN:
                    self.tetris.move_block(0, 1)
                if event.key == pygame.K_UP:
                    self.tetris.rotate_block()
        return True

    def run(self):
        pygame.display.set_caption("Tetris")

        running = True
        while running:
            if not self.event_handler():
                running = False

            self.screen.fill((255, 255, 255))
            self.draw_board()
            




            # Step the game
            self.tetris.step(self.game_speed)

            self.draw_block(self.tetris.current_block)


            # Draw the screen
            pygame.display.flip() 
            pygame.time.Clock().tick(self.fps)

    def quit(self):
        pygame.quit()

