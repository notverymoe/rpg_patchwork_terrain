# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



import math

# // Util Methods // #

def ceil_to_ideal_layer(value, add=0.0, offset=0.0):
    return ceil_to(IDEAL_LAYER, value, add, offset)

def ceil_to_plate_height(value, add=0.0, offset=0.0):
    return ceil_to(PLATE_HEIGHT, value, add, offset)

def ceil_to(multiple, value, add=0.0, offset=0.0):
    return math.ceil((offset + value)/multiple)*multiple + multiple*add - offset

# // Common // #

BASE_MM_PER_M = 38/1.7; # Scientifically deterimed by looking at minatures

BASE_GRID_SIZE = 50
BASE_MINI_SIZE = 32

IDEAL_LAYER = 0.6 # Ideal layer thickness is divisble by 0.2mm/0.3mm
IDEAL_WALL  = 1.2 # Ideal wall thickness is divisible by 0.6mm/0.4mm

# // Key // #

KEY_MAGNET_DIA    = 6.3
KEY_MAGNET_RAD    = KEY_MAGNET_DIA/2
KEY_MAGNET_HEIGHT = 3.0

KEY_ALIGNMENT_OFFSET = BASE_GRID_SIZE/4
KEY_ALIGNMENT_LENGTH = 6.0
KEY_ALIGNMENT_WIDTH  = 1.6
KEY_ALIGNMENT_WIDTH_TOLERANCE   = 0.2
KEY_ALIGNMENT_PROFILE_TOLERANCE = 0.3

# // Lock // #

LOCK_HEIGHT   = 2.0
LOCK_DEPTH    = 6.0
LOCK_SHOULDER = 2.5
LOCK_WIDTH    = 12

# // Plate // #

PLATE_SIZE = BASE_GRID_SIZE
PLATE_HEIGHT = max(
    ceil_to_ideal_layer(      LOCK_HEIGHT, 4),
    ceil_to_ideal_layer(KEY_MAGNET_HEIGHT, 2),
)

PLATE_CHAMFER = min(IDEAL_WALL, (PLATE_HEIGHT-LOCK_HEIGHT-2*IDEAL_LAYER)/2 )

PLATE_WIDTH_FRAME   = LOCK_DEPTH

# Lattice width fudges the ideal_wall rule, should be 2*IDEAL_WALL
# so the base has 2 full perims we use 1.3x to force a single fat
# perim instead in 0.6mm. In 0.4mm it's 2 thin perims. It would
# probably be best to have 2 full perims, but it ends up looking
# rather thick, aesthetically. 
PLATE_WIDTH_LATTICE = KEY_ALIGNMENT_WIDTH + 2*KEY_ALIGNMENT_WIDTH_TOLERANCE + 2*PLATE_CHAMFER + 1.3*IDEAL_WALL


# // Tile // #

TILE_SPACING_TOL = 0.2

TILE_SIZE = BASE_GRID_SIZE - TILE_SPACING_TOL

TILE_THICKNESS = max(
    ceil_to_ideal_layer(     PLATE_HEIGHT, -2),
    ceil_to_ideal_layer(KEY_MAGNET_HEIGHT,  2),
)

TILE_WALL_WIDTH = 8
TILE_WALL_PARTIAL_HEIGHT = ceil_to_plate_height(0.8 * BASE_MM_PER_M)

# // Sanity Checks // #

assert 2*TILE_WALL_WIDTH + BASE_MINI_SIZE <= TILE_SIZE, "Not enough room for both walls and miniatures on tile"
