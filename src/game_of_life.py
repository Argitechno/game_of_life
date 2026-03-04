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
    print ( "end" )

def make_grid ( ):
    return [
        [ random.random ( ) < SEED_DENSITY for _ in range ( GRID_WIDTH )]
        for _ in range ( GRID_HEIGHT )
    ]

if __name__ == "__main__":
    main ( )
