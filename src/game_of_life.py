"""
game_of_life_gif.py
Author: Argitechno
Date: 03-04-2026
Description: Conway's Game of Life ---
             Records frames of the game of life to a looping gif.
"""

import random
from PIL import Image, ImageDraw

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

GRID_WIDTH = 40
GRID_HEIGHT = 30
SEED_DENSITY = 0.3
MAX_FRAMES   = 300
OUTPUT_FILE  = "game_of_life.gif"

CELL_SIZE_PX = 14
PADDING_PX   = 10
IMAGE_WIDTH  = GRID_WIDTH  * CELL_SIZE_PX + PADDING_PX * 2
IMAGE_HEIGHT = GRID_HEIGHT * CELL_SIZE_PX + PADDING_PX * 2

def main ( ):
    grid   = make_grid ( )
    frames = []

    print ( f"Recording {MAX_FRAMES} frames..." )

    for _ in range ( MAX_FRAMES ):
        frames.append ( render_grid_frame ( grid, get_palette ( ) ) )
        grid = step_grid ( grid )

    print ( f"Saving {OUTPUT_FILE}..." )
    frames [ 0 ].save (
        OUTPUT_FILE,
        save_all=True,
        append_images=frames [ 1: ],
        optimize=False,
        duration=83,   # ~12 fps
        loop=0,
    )
    print ( "Done!" )

def make_grid ( ):
    return [
        [ random.random ( ) < SEED_DENSITY for _ in range ( GRID_WIDTH )]
        for _ in range ( GRID_HEIGHT )
    ]

def count_neighbors ( grid, row, col ):
    total = 0
    for neighbor_row in (-1, 0, 1):
        for neighbor_col in (-1, 0, 1):
            is_self = neighbor_row == 0 and neighbor_col == 0
            if is_self:
                continue
            x_pos = ( row + neighbor_row ) % GRID_HEIGHT
            y_pos = ( col + neighbor_col ) % GRID_WIDTH
            total += grid [ x_pos ] [ y_pos ]
    return total

def step_grid ( grid ):
    new_grid = [ [ False ] * GRID_WIDTH for _ in range ( GRID_HEIGHT ) ]
    for row in range ( GRID_HEIGHT ):
        for col in range ( GRID_WIDTH ):
            neighbors = count_neighbors ( grid, row, col )
            is_alive = grid [ row ] [ col ]
            new_grid [ row ] [ col ] = neighbors == 3 or ( is_alive and neighbors == 2 )
    return new_grid

def render_grid_frame ( grid, palette ):
    image = Image.new ( "RGBA", ( IMAGE_WIDTH, IMAGE_HEIGHT ), palette [ "dead" ] )
    draw  = ImageDraw.Draw ( image )
    for row in range ( GRID_HEIGHT ):
        for col in range ( GRID_WIDTH ):
            x     = PADDING_PX + col * CELL_SIZE_PX
            y     = PADDING_PX + row * CELL_SIZE_PX
            color = palette [ "alive" ] if grid [ row ] [ col ] else palette [ "dead" ]
            draw.rectangle ( [ x+1, y+1, x + CELL_SIZE_PX - 2, y + CELL_SIZE_PX - 2 ], fill=color )
    return image

def get_palette ():
    return { "alive": ( 0, 3, 255, 255 ), "dead": ( 0, 0, 0, 255 ) }

if __name__ == "__main__":
    main ( )
