# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



from build123d import *

import patchwork_util as util
import patchwork_cfg  as cfg

import patchwork_parts.key as key

TILE_THICKNESS_MIN  = cfg.IDEAL_LAYER*4
TILE_THICKNESS_WALL = cfg.IDEAL_WALL*3
TILE_THICKNESS_CUT  = cfg.TILE_THICKNESS-TILE_THICKNESS_MIN

@util.copy_cache
def build(tile_size = cfg.TILE_SIZE):
    tile_base  = _tile_base(tile_size)
    cut_key    = key.build_alignment_slots()
    cut_magnet = key.build_magnet_cut()
    cut_inner  = _inner_cut(tile_size)

    return tile_base - [
        cut_inner,
        cut_magnet,
        cut_key,
    ]

@util.copy_cache
def _tile_base(tile_size = cfg.TILE_SIZE):
    with BuildPart() as tile:
        # Main tile body
        with BuildSketch() as sketch:
            Rectangle(tile_size, tile_size)
        extrude(amount=cfg.TILE_THICKNESS)

        # We chamfer the bottom edge of the tile to provide a location
        # to add supports without affecting the mating surface between
        # tiles. Depending on your print angle, it will also be paraelel
        # to the print surface, which makes it a little easier to place
        # manual supports vs a hard edge.
        #
        # It also makes it easier to pick up if the tile is flat and on
        # a baseplate edge.
        chamfer(tile.edges().filter_by(lambda e : e.start_point().Z == 0 and e.end_point().Z == 0), length=TILE_THICKNESS_WALL/2)

    return tile.part

#################
# # Inner Cut # #
#################

@util.copy_cache
def _inner_cut(tile_size = cfg.TILE_SIZE):
    inner_profile = extrude(_profile_cut_inner(tile_size), TILE_THICKNESS_CUT)

    # We chamfer the inner edges to reduce the stress point created
    # by the hollowed out interior. A fillet would be better at this,
    # but this should help printability on this internal edge.
    edges = inner_profile.edges().filter_by(_find_inner_cut_bevel_edges)
    return inner_profile.chamfer(length=inner_profile.max_fillet(edges, max_iterations=20), length2=None, edge_list=edges)

@util.copy_cache
def _profile_cut_inner(tile_size = cfg.TILE_SIZE):
    with BuildSketch() as cut:

        # We cut out a large portion of the base to hollow it out:
        # - Regular resin hollowing is hard to use here because of how small the part is
        # - It provides a cavity where support material bumps wont affect the piece
        RectangleRounded(
            tile_size-2*TILE_THICKNESS_WALL,
            tile_size-2*TILE_THICKNESS_WALL,
            TILE_THICKNESS_WALL/2,
        )


        # We've tried islands for the alignment key to save more resin
        # but most slicers will attempt to auto-support between them,
        # so we've opted to prefer simplicity here instead.
        with Locations(Rotation(0,0,0), Rotation(0,0,90)):
            RectangleRounded(
                2*cfg.KEY_ALIGNMENT_OFFSET + (cfg.KEY_ALIGNMENT_LENGTH + 2*cfg.IDEAL_WALL + 2*cfg.KEY_ALIGNMENT_PROFILE_TOLERANCE), 
                cfg.KEY_ALIGNMENT_WIDTH  + 2*cfg.IDEAL_WALL + 2*cfg.KEY_ALIGNMENT_WIDTH_TOLERANCE,
                cfg.IDEAL_WALL, 
                mode=Mode.SUBTRACT
            )
        
        Circle(radius=cfg.KEY_MAGNET_RAD + 1.5*cfg.IDEAL_WALL, mode=Mode.SUBTRACT)

    return cut.sketch

def _find_inner_cut_bevel_edges(e: Edge):
    z0 = e.vertices()[0].Z
    z1 = e.vertices()[0].Z if len(e.vertices()) < 2 else e.vertices()[1].Z
    return (z0 == z1) and (z0 > 0)
