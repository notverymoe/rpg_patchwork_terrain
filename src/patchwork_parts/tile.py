# // Copyright 2025 Natalie Baker // Apache v2 // #

import cadquery as cq

import patchwork_ext
import patchwork_cfg as cfg

import patchwork_parts.key as key;

TILE_THICKNESS_MIN  = 2.0
TILE_THICKNESS_WALL = 3.0

TILE_THICKNESS_CUT = cfg.TILE_THICKNESS-TILE_THICKNESS_MIN

def build_single(tile_size=cfg.TILE_SIZE):
    FILLET_RADIUS = min(TILE_THICKNESS_CUT*0.33, cfg.IDEAL_WALL*0.5)
    return (
        cq.Workplane()
            .rect(tile_size, tile_size).extrude(cfg.TILE_THICKNESS)
            .cut(build_cut_inner()
                .faces(">Z")
                .fillet(FILLET_RADIUS)
            )
                .faces("<Z")
                .fillet(FILLET_RADIUS)
            .cut(build_cut_magnet())
            .cut(key.build_alignment(
                cfg.KEY_ALIGNMENT_OFFSET,
                cfg.KEY_ALIGNMENT_WIDTH,
                cfg.KEY_ALIGNMENT_WIDTH_TOLERANCE,
                cfg.KEY_ALIGNMENT_PROFILE_TOLERANCE
            ))
    )

def build_cut_inner(tile_size = cfg.TILE_SIZE):
    return (
        cq.Workplane()
            # Recess
            .rectRound(
                TILE_THICKNESS_WALL/2,
                tile_size-2*TILE_THICKNESS_WALL,
                tile_size-2*TILE_THICKNESS_WALL,
            )
            .extrude(TILE_THICKNESS_CUT)

            # Alignment Key Walls
            .polarArray(cfg.KEY_ALIGNMENT_OFFSET, 0, 360, 4)
            .rectRound(
                cfg.IDEAL_WALL, 
                cfg.KEY_ALIGNMENT_LENGTH + 2*cfg.IDEAL_WALL + 2*cfg.KEY_ALIGNMENT_PROFILE_TOLERANCE, 
                cfg.KEY_ALIGNMENT_WIDTH  + 2*cfg.IDEAL_WALL + 2*cfg.KEY_ALIGNMENT_WIDTH_TOLERANCE
            )
            .cutThruAll()

            # Magnet Walls
            .circle(cfg.KEY_MAGNET_DIA/2 + 1.5*cfg.IDEAL_WALL)
            .cutThruAll()
    )

def build_cut_magnet():
    return (
        cq.Workplane()
            # Magnet Hole
            .cylinder(
                cfg.KEY_MAGNET_HEIGHT,
                cfg.KEY_MAGNET_DIA/2,
                centered=[True, True, False]
            )
            # Removal Slot
            .moveTo().box(
                cfg.KEY_MAGNET_DIA*2, 
                cfg.KEY_MAGNET_DIA/3*2, 
                cfg.KEY_MAGNET_HEIGHT, 
                centered=[True, True, False]
            )
                # Add slope to ends
                .edges("|Y")
                .chamfer(cfg.KEY_MAGNET_HEIGHT-TILE_THICKNESS_MIN)
                # Rotate 45 def to clear alignment key
                .rotateAboutCenter([0,0,1], 45)
            # Smooth between magnet hole and removal slot
            .edges("|Z")
            .fillet(cfg.IDEAL_WALL/2)
    )

if (__name__ == '__cq_main__'):
    show_object(build_single())

if (__name__ == '__main__'):
    build_single()