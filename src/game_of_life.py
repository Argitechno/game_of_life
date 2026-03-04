"""
game_of_life_gif.py
Author: Argitechno
Date: 03-04-2026
Description: Conway's Game of Life ---
             Records frames of the game of life to a looping gif.
"""

import random

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

GRID_WIDTH = 4
GRID_HEIGHT = 3
SEED_DENSITY = 0.3

def main ( ):
    grid = make_grid ( )
    print ( grid )
    grid = step_grid ( grid )
    print ( grid )
    print ( "end" )

def make_grid ( ):
    return [
        [ random.random ( ) < SEED_DENSITY for _ in range ( GRID_WIDTH )]
        for _ in range ( GRID_HEIGHT )
    ]

def count_neighbors ( grid, row, col):
    total = 0
    for neighbor_row in (-1, 0, 1):
        for neighbor_col in (-1, 0, 1):
            is_self = row == 0 and col == 0
            if is_self:
                continue
            x_pos = ( row + neighbor_row ) % GRID_HEIGHT
            y_pos = ( col + neighbor_col ) % GRID_WIDTH
            total += grid [ x_pos ] [ y_pos ]
    return total

def step_grid ( grid ):
    new_grid = [[False] * GRID_WIDTH for _ in range ( GRID_HEIGHT) ]
    for row in range (GRID_HEIGHT):
        for col in range (GRID_HEIGHT):
            neighbors = count_neighbors ( grid, row, col)
            is_alive = grid[row][col]
            new_grid[row][col] = neighbors == 3 or (is_alive and neighbors == 2)
    return new_grid

if __name__ == "__main__":
    main ( )
