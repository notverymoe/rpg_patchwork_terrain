# // Copyright 2025 Natalie Baker // Apache v2 // #

import cadquery as cq

import patchwork_cfg as cfg
import patchwork_ext

def build_alignment(key_offset = cfg.KEY_ALIGNMENT_OFFSET, key_width =  cfg.KEY_ALIGNMENT_WIDTH, width_tol = 0, profile_tol = -1):
    single_key = (
        build_alignment_single(key_width, width_tol, profile_tol)
            .translate([key_offset, 0, 0])
    )
    
    return (
        cq.Workplane()
            .union(single_key)
            .union(single_key.rotate([0,0,0], [0,0,1],  90))
            .union(single_key.rotate([0,0,0], [0,0,1], 180))
            .union(single_key.rotate([0,0,0], [0,0,1], 270))
    )

def build_alignment_single(width = cfg.KEY_ALIGNMENT_WIDTH, width_tol = 0, profile_tol = -1):
    if profile_tol < 0:
        profile_tol = width_tol

    return (
        cq.Workplane("XZ")
            .polyface([
                ( 3.00, -0.25),
                ( 2.00,  1.00),
                (-2.00,  1.00),
                (-3.00, -0.25)
            ])
            .offset2D(profile_tol)
            .extrude((width + 2*width_tol)/2, both=True)
    )

if (__name__ == '__cq_main__'):
    show_object(build_alignment())

if (__name__ == '__main__'):
    build_alignment()