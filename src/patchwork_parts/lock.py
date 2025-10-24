# // Copyright 2025 Natalie Baker // Apache v2 // #

import cadquery as cq

import patchwork_ext
import patchwork_cfg as cfg

def build_clip(thickness = cfg.LOCK_HEIGHT):
    return (
        cq.Workplane()
            .addPending(profile_clip_outer()).extrude(thickness/2, both=True)
            .addPending(profile_clip_inner()).cutThruAll()
    )

def build_slot(thickness = cfg.LOCK_HEIGHT):
    return profile_slot().extrude(thickness/2, both=True)

def profile_clip_outer():
    return cq.Workplane().polyline([
        (cfg.LOCK_WIDTH/2,                           0.0),
        (cfg.LOCK_WIDTH/2,       cfg.LOCK_SHOULDER      ),
        (cfg.LOCK_WIDTH/2 - 0.8, cfg.LOCK_SHOULDER      ),
        (cfg.LOCK_WIDTH/2 - 1.2, cfg.LOCK_SHOULDER + 0.4),
        (cfg.LOCK_WIDTH/2 - 1.1, cfg.LOCK_DEPTH    + 0.1),
        (cfg.LOCK_WIDTH/2,       cfg.LOCK_DEPTH    + 0.2),
        (cfg.LOCK_WIDTH/2 - 0.8, cfg.LOCK_DEPTH    + 1.2),
        (cfg.LOCK_WIDTH/2 - 2.6, cfg.LOCK_DEPTH    + 2.8),
        (cfg.LOCK_WIDTH/2 - 3.1, cfg.LOCK_DEPTH    + 3.0),
        (cfg.LOCK_WIDTH/2 - 3.9, cfg.LOCK_DEPTH    + 3.0),
        (cfg.LOCK_WIDTH/2 - 4.1, cfg.LOCK_DEPTH    + 2.8),
        (cfg.LOCK_WIDTH/2 - 4.2, cfg.LOCK_DEPTH    + 2.5),
        (cfg.LOCK_WIDTH/2 - 3.8, cfg.LOCK_SHOULDER + 0.4),
        (cfg.LOCK_WIDTH/2 - 4.2, cfg.LOCK_SHOULDER      ),
        (                   0.0, cfg.LOCK_SHOULDER      ),
    ]).mirrorX().mirrorY()

def profile_clip_inner():
    return cq.Workplane().polyface([
        (cfg.LOCK_WIDTH/2 - 1.7, cfg.LOCK_SHOULDER/2 ),
        (cfg.LOCK_WIDTH/2 - 2.3, cfg.LOCK_SHOULDER   ),
        (cfg.LOCK_WIDTH/2 - 2.1, cfg.LOCK_DEPTH + 0.8),
        (cfg.LOCK_WIDTH/2 - 3.1, cfg.LOCK_DEPTH + 1.8),
        (cfg.LOCK_WIDTH/2 - 2.7, cfg.LOCK_SHOULDER   ),
        (cfg.LOCK_WIDTH/2 - 3.2, cfg.LOCK_SHOULDER/2 ),
    ]).mirrorX().mirrorY()

def profile_slot():
    return cq.Workplane("XY").polyline([
        (cfg.LOCK_WIDTH/2 + 0.2,                     0.0),
        (cfg.LOCK_WIDTH/2 + 0.2, cfg.LOCK_SHOULDER + 0.4),
        (cfg.LOCK_WIDTH/2 - 0.7, cfg.LOCK_SHOULDER + 0.4),
        (cfg.LOCK_WIDTH/2 - 1.0, cfg.LOCK_SHOULDER + 0.7),
        (cfg.LOCK_WIDTH/2 - 1.0, cfg.LOCK_DEPTH         ),
        (cfg.LOCK_WIDTH/2 + 0.2, cfg.LOCK_DEPTH         ),
        (cfg.LOCK_WIDTH/2 + 0.2, cfg.LOCK_DEPTH    + 3.3),
        (cfg.LOCK_WIDTH/2 - 5.2, cfg.LOCK_DEPTH    + 3.3),
        (cfg.LOCK_WIDTH/2 - 5.2, cfg.LOCK_SHOULDER + 0.7),
        (cfg.LOCK_WIDTH/2 - 5.8, cfg.LOCK_SHOULDER + 0.4),
        (                   0.0, cfg.LOCK_SHOULDER + 0.4),
    ]).mirrorX().mirrorY()

if (__name__ == '__cq_main__'):
    show_object(build_slot().translate([0,0,-cfg.LOCK_HEIGHT*2]))
    show_object(build_clip().translate([0,0,-cfg.LOCK_HEIGHT]))
    show_object(
        cq.Workplane()
            .rect(cfg.LOCK_WIDTH, cfg.LOCK_DEPTH*2)
    )

if (__name__ == '__main__'):
    build_clip()