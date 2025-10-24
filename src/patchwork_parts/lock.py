# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



from build123d import *

import patchwork_util as util
import patchwork_cfg  as cfg

# ############## #
# # Lock, Clip # # 
# ############## #

@util.copy_cache
def build_clip():
    return extrude(build_clip_profile(), amount=(cfg.LOCK_HEIGHT-cfg.IDEAL_LAYER)/2, both=True)

@util.copy_cache
def build_clip_profile():
    return _clip_profile_outer() - _clip_profile_inner()

@util.copy_cache
def _clip_profile_outer():
    with BuildSketch() as profile:
        with BuildLine() as profile_line:
            Polyline(*CLIP_PROFILE_OUTER)
            mirror(about=Plane.XZ)
            mirror(about=Plane.YZ)
        make_face()
    return profile.sketch

@util.copy_cache
def _clip_profile_inner():
    with BuildSketch() as profile:
        Polygon(*CLIP_PROFILE_INNER, align=None)
        Polygon(*util.geom.mirror( 'x', CLIP_PROFILE_INNER), align=None)
        Polygon(*util.geom.mirror( 'y', CLIP_PROFILE_INNER), align=None)
        Polygon(*util.geom.mirror('xy', CLIP_PROFILE_INNER), align=None)
    return profile.sketch

# ############## #
# # Lock, Slot # # 
# ############## #

@util.copy_cache
def build_slot():
    return extrude(build_slot_profile(), amount=cfg.LOCK_HEIGHT/2, both=True)

@util.copy_cache
def build_slot_profile():
    with BuildSketch() as profile:
        with BuildLine() as profile_line:
            Polyline(*SLOT_PROFILE)
            mirror(about=Plane.XZ)
            mirror(about=Plane.YZ)
        make_face()
    return profile.sketch

# ############# #
# # Constants # # 
# ############# #

CLIP_PROFILE_OUTER = [
    (cfg.LOCK_WIDTH/2,                           0.0),
    (cfg.LOCK_WIDTH/2,       cfg.LOCK_SHOULDER      ),
    (cfg.LOCK_WIDTH/2 - 0.8, cfg.LOCK_SHOULDER      ),
    (cfg.LOCK_WIDTH/2 - 1.2, cfg.LOCK_SHOULDER + 0.4),

    # Locking part extends past the depth, this hopefully
    # accounts for some corner overshoot, as the perfectly
    # sized clip is slightly short. Could have used slope
    # like the entrace, but that would reduce clamp force
    (cfg.LOCK_WIDTH/2 - 1.1, cfg.LOCK_DEPTH    + 0.1), 
    (cfg.LOCK_WIDTH/2,       cfg.LOCK_DEPTH    + 0.1), 

    # Must line up with the above to ensure the full clip
    # width is printed
    (cfg.LOCK_WIDTH/2,       cfg.LOCK_DEPTH    + 0.8), 
    
    # Tip
    (cfg.LOCK_WIDTH/2 - 3.0, cfg.LOCK_DEPTH    + 3.0),
    (cfg.LOCK_WIDTH/2 - 4.2, cfg.LOCK_DEPTH    + 3.0),

    # Return Slope, has slope to renforce vs bending
    (cfg.LOCK_WIDTH/2 - 3.8, cfg.LOCK_SHOULDER + 0.4),
    (cfg.LOCK_WIDTH/2 - 4.2, cfg.LOCK_SHOULDER      ),
    (                   0.0, cfg.LOCK_SHOULDER      ),
]

# Clip inner cut is designed to add flexibility to the tines,
# to avoid weakening them too much it is tuned to ensure that
# there are two ~0.6mm perims. Confirm perim count after
# adjustment.
CLIP_PROFILE_INNER = [
    (cfg.LOCK_WIDTH/2 - 1.7, cfg.LOCK_SHOULDER/2 ),
    (cfg.LOCK_WIDTH/2 - 2.3, cfg.LOCK_SHOULDER   ),
    (cfg.LOCK_WIDTH/2 - 2.1, cfg.LOCK_DEPTH + 0.8),
    (cfg.LOCK_WIDTH/2 - 3.1, cfg.LOCK_DEPTH + 1.8),
    (cfg.LOCK_WIDTH/2 - 2.7, cfg.LOCK_SHOULDER   ),
    (cfg.LOCK_WIDTH/2 - 3.2, cfg.LOCK_SHOULDER/2 ),
]

SLOT_PROFILE = [
    # Spike at mid-point, this allows fast moving
    # undertuned printers not overshoot the outer
    # frame profile
    (cfg.LOCK_WIDTH/2 + 1.0,                     0.0),
    (cfg.LOCK_WIDTH/2 + 0.1,                     0.3),

    # Start of slot shape
    (cfg.LOCK_WIDTH/2 + 0.2, cfg.LOCK_SHOULDER + 0.4),

    # Small slope to help with inserting clip
    (cfg.LOCK_WIDTH/2 - 0.7, cfg.LOCK_SHOULDER + 0.4),
    (cfg.LOCK_WIDTH/2 - 1.0, cfg.LOCK_SHOULDER + 0.7),

    (cfg.LOCK_WIDTH/2 - 1.0, cfg.LOCK_DEPTH         ),
    (cfg.LOCK_WIDTH/2 + 0.2, cfg.LOCK_DEPTH         ),
    (cfg.LOCK_WIDTH/2 + 0.2, cfg.LOCK_DEPTH    + 3.3),
    (cfg.LOCK_WIDTH/2 - 5.2, cfg.LOCK_DEPTH    + 3.3),

    # Fill middle bit, assists with briding when infill
    # direction is ideal.
    (cfg.LOCK_WIDTH/2 - 5.2, cfg.LOCK_SHOULDER + 0.7),
    (cfg.LOCK_WIDTH/2 - 5.8, cfg.LOCK_SHOULDER + 0.4),
    (                   0.0, cfg.LOCK_SHOULDER + 0.4),
]
