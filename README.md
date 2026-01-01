# PyTetris

A classic Tetris game implementation in Python using NumPy for game logic and Pygame for the user interface.

## Features

- 🎮 Classic Tetris gameplay with 7 different block shapes (I, O, Z, Zr, L, Lr, T)
- 🎨 Colorful block rendering with 8 different colors
- 📊 Score tracking and level progression
- 🧹 Automatic line clearing when rows are filled
- ⚡ Smooth gameplay with configurable game speed

## Requirements

- Python >= 3.13
- NumPy >= 2.4.0
- Pygame >= 2.6.1

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd pytetris
```

2. Install dependencies using `uv` (recommended):
```bash
uv sync
```

Or install manually with pip:
```bash
pip install numpy pygame
```

## How to Run

Run the game using:
```bash
python main.py
```

Or if using `uv`:
```bash
uv run main.py
```

## Controls

- **Left Arrow** (←): Move block left
- **Right Arrow** (→): Move block right
- **Down Arrow** (↓): Move block down (soft drop)
- **Up Arrow** (↑): Rotate block clockwise

## Game Mechanics

- Blocks fall automatically at a configurable speed
- Complete horizontal lines to clear them and earn points
- Score increases with each cleared line: `100 * (level + 1)`
- Level increases every 10 lines cleared
- Game ends when blocks reach the top of the board

## Project Structure

- `tetris.py`: Core game logic including block management, collision detection, and line clearing
- `pygame_ui.py`: Pygame-based user interface and rendering
- `main.py`: Entry point that initializes and runs the game
- `pyproject.toml`: Project configuration and dependencies

## Configuration

You can customize the game in `main.py`:

```python
BOARD_WIDTH = 10      # Width of the game board
BOARD_HEIGHT = 15     # Height of the game board
BLOCK_SIZE = 30       # Size of each block in pixels
FONT_SIZE = 36        # Font size for text
FPS = 60              # Frames per second
GAME_SPEED = 1        # Seconds between automatic block drops
```

## Block Shapes

The game includes 7 classic Tetris pieces:
- **I**: Straight line (4 blocks)
- **O**: Square (2x2)
- **Z**: Zigzag shape
- **Zr**: Reverse zigzag
- **L**: L-shaped piece
- **Lr**: Reverse L-shaped piece
- **T**: T-shaped piece

## License

This project is open source and available for educational purposes.

