# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #

from build123d import *

import patchwork_util as util
import patchwork_cfg  as cfg

#################
# # Alignment # #
#################

@util.copy_cache
def build_alignment_tabs():
    return build_alignment(
        cfg.KEY_ALIGNMENT_OFFSET,
        cfg.KEY_ALIGNMENT_WIDTH
    )

@util.copy_cache
def build_alignment_slots():
    return build_alignment(
        cfg.KEY_ALIGNMENT_OFFSET,
        cfg.KEY_ALIGNMENT_WIDTH,
        cfg.KEY_ALIGNMENT_WIDTH_TOLERANCE,
        cfg.KEY_ALIGNMENT_PROFILE_TOLERANCE
    )

def build_alignment(key_offset = cfg.KEY_ALIGNMENT_OFFSET, key_width =  cfg.KEY_ALIGNMENT_WIDTH, width_tol = 0, profile_tol = -1):
    part = Pos(key_offset, 0, 0) * _alignment_single(key_width, width_tol, profile_tol)
    return Part() + [
        part,
        Rotation(0,0, 90) * part,
        Rotation(0,0,180) * part,
        Rotation(0,0,270) * part,
    ]

def _alignment_single(width = cfg.KEY_ALIGNMENT_WIDTH, width_tol = 0, profile_tol = -1):
    if profile_tol < 0:
        profile_tol = width_tol

    with BuildPart() as alignment:
        with BuildSketch(Plane.XZ) as sketch:
            Polygon(*[
                ( 3.00, -0.25),
                ( 2.00,  1.00),
                (-2.00,  1.00),
                (-3.00, -0.25)
            ], align=None)
            if profile_tol > 0:
                offset(amount = profile_tol)
        extrude(amount=width/2 + width_tol, both=True)

    return alignment.part

##############
# # Magnet # #
##############

@util.copy_cache
def build_magnet_cut():
    return extrude(build_magnet_cut_profile(), amount=cfg.KEY_MAGNET_HEIGHT)

@util.copy_cache
def build_magnet_cut_profile():
    with BuildSketch() as cut:
        # Magnet Hole
        Circle(cfg.KEY_MAGNET_RAD)
        # Removal Slot
        with Locations(Rotation(0,0,45)):
            Rectangle(cfg.KEY_MAGNET_RAD*4, cfg.KEY_MAGNET_RAD/5*7)
        # Smooth intersection between slot and magnet
        fillet(
            cut.vertices().filter_by(lambda p : all([abs(v) <= cfg.KEY_MAGNET_RAD for v in [p.X, p.Y]])), 
            radius=cfg.KEY_MAGNET_RAD*0.5
        )
    return cut.sketch
