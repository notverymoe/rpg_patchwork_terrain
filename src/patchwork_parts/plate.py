# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



from build123d import *

import patchwork_util as util
import patchwork_cfg  as cfg

import patchwork_parts.lock as lock
import patchwork_parts.key as key

def build(
    grid = [
        [True, True, True,],
        [True, True, True,],
        [True, True, True,],
    ]
):
    frame_inner = _frame_inner()

    parts = []
    for y, row in enumerate(grid):
        for x, hasTile in enumerate(row):
            if not hasTile:
                continue

            edge_xp = not _try_get(grid, y,   x+1, False)
            edge_yp = not _try_get(grid, y+1, x,   False)
            edge_xn = not _try_get(grid, y,   x-1, False)
            edge_yn = not _try_get(grid, y-1, x,   False)

            parts.append(Pos(x*cfg.PLATE_SIZE, y*cfg.PLATE_SIZE, 0) * _frame_inner_masked(edge_xp, edge_yp, edge_xn, edge_yn))
            if edge_xp or edge_yp or edge_xn or edge_yn:
                parts.append(Pos(x*cfg.PLATE_SIZE, y*cfg.PLATE_SIZE, 0) * _frame_outer(edge_xp, edge_yp, edge_xn, edge_yn))

    parts.extend(_frame_outer_joins(grid))
    return Part() + parts

###################
# # Outer Frame # #
###################

@util.copy_cache
def _frame_outer(
    edge_xp = True,
    edge_yp = True,
    edge_xn = True,
    edge_yn = True,
):
    if not edge_xp and not edge_yp and not edge_xn and not edge_yn:
        return None

    frame_side = _frame_outer_side()

    parts = []
    parts.append(frame_side if edge_yn else None)
    parts.append((Rotation(0,0, 90) * frame_side) if edge_xp else None)
    parts.append((Rotation(0,0,180) * frame_side) if edge_yp else None)
    parts.append((Rotation(0,0,270) * frame_side) if edge_xn else None)

    offset = (cfg.PLATE_SIZE-cfg.PLATE_WIDTH_FRAME)/2
    parts.append(_frame_outer_corner(Pos(-offset,-offset,0),    0, edge_xn, edge_yn))
    parts.append(_frame_outer_corner(Pos( offset,-offset,0),   90, edge_xp, edge_yn))
    parts.append(_frame_outer_corner(Pos( offset, offset, 0), 180, edge_xp, edge_yp))
    parts.append(_frame_outer_corner(Pos(-offset, offset, 0), 270, edge_xn, edge_yp))

    return Part() + [p for p in parts if p]

@util.copy_cache
def _frame_outer_side():
    edge = Pos(0,cfg.PLATE_WIDTH_FRAME/2,0) * Rotation(0,0,90) * extrude(_profile_frame_outer(), amount=(cfg.PLATE_SIZE-2*cfg.PLATE_WIDTH_FRAME)/2, both=True)
    slot = lock.build_slot()
    return (
        Pos(0,-cfg.PLATE_SIZE/2,0) * (edge - [
            Pos(-cfg.PLATE_SIZE/4, 0, cfg.PLATE_HEIGHT/2) * slot,
            Pos( cfg.PLATE_SIZE/4, 0, cfg.PLATE_HEIGHT/2) * slot,
        ])
    )

@util.copy_cache
def _profile_frame_outer():
    with BuildSketch(Plane.XZ) as profile:
        Rectangle(cfg.PLATE_WIDTH_FRAME, cfg.PLATE_HEIGHT, align=(Align.CENTER, Align.MIN))
        chamfer(profile.vertices(), length=cfg.PLATE_CHAMFER)
    return profile.sketch

#############################
# # Outer Frame - Corners # #
#############################

def _frame_outer_corner(offset, angle, a, b):
    if a and b:
        return offset * Rotation(0,0,angle) * _frame_outer_corner_round()
    elif a:
        return offset * _frame_outer_corner_square()
    elif b:
        return offset * Rotation(0,0,90) * _frame_outer_corner_square()
    return None

@util.copy_cache
def _frame_outer_corner_round():
    return Pos(cfg.PLATE_WIDTH_FRAME/2,cfg.PLATE_WIDTH_FRAME/2,0) * revolve(Pos(-cfg.PLATE_WIDTH_FRAME/2,0,0) * _profile_frame_outer(), Axis.Z, 90)

@util.copy_cache
def _frame_outer_corner_square():
    return extrude(_profile_frame_outer(), amount=cfg.PLATE_WIDTH_FRAME/2, both=True)

###########################
# # Outer Frame - Joins # #
###########################

def _frame_outer_joins(grid):
    parts = []
    join = _frame_outer_join()

    for y in range(1,len(grid)):
        for x in range(1,len(grid[y])):
            
            solid_pxpy = grid[y  ][x  ]
            solid_pxny = grid[y-1][x  ]
            solid_nxpy = grid[y  ][x-1]
            solid_nxny = grid[y-1][x-1]

            connect = (
                    ((    solid_pxpy and    solid_nxny) and (not solid_pxny or not solid_nxpy)) 
                 or ((not solid_pxpy or not solid_nxny) and (    solid_pxny and    solid_nxpy))
            )
            
            if connect:
                count = sum([solid_pxpy, solid_pxny, solid_nxpy, solid_nxny])
                
                cuts = []
                if not solid_pxpy: 
                    cuts.append(_frame_outer_join_cut(0, count <= 2))
                if not solid_nxpy: 
                    cuts.append(_frame_outer_join_cut(90, count <= 2))
                if not solid_nxny: 
                    cuts.append(_frame_outer_join_cut(180, count <= 2))
                if not solid_pxny:
                    cuts.append(_frame_outer_join_cut(270, count <= 2))

                parts.append(Pos((x-0.5)*cfg.PLATE_SIZE, (y-0.5)*cfg.PLATE_SIZE, 0.0) * (join - cuts))
    return parts

@util.copy_cache
def _frame_outer_join():
    with BuildPart() as join:
        with BuildSketch() as frame:
            Rectangle(cfg.PLATE_WIDTH_FRAME*2, cfg.PLATE_WIDTH_FRAME*2)
            fillet(frame.vertices(), radius=cfg.PLATE_WIDTH_FRAME/2)
        extrude(amount=cfg.PLATE_HEIGHT)
    return join.part

@util.copy_cache
def _frame_outer_join_cut(angle, do_fillet):
    with BuildPart() as join:
        with BuildSketch() as cut:
            Rectangle(cfg.PLATE_SIZE, cfg.PLATE_SIZE, align=Align.MIN)
            if do_fillet:
                fillet(cut.vertices(),radius=cfg.PLATE_WIDTH_FRAME)
        extrude(amount=cfg.PLATE_HEIGHT)
    return Rotation(0,0,angle) * join.part

###################
# # Inner Frame # #
###################

@util.copy_cache
def _frame_inner_masked(
    edge_xp = True,
    edge_yp = True,
    edge_xn = True,
    edge_yn = True,
):
    cuts = []
    
    if edge_xp:
        cuts.append(Pos(cfg.PLATE_SIZE/2,0,0) * Box(cfg.PLATE_WIDTH_FRAME, cfg.PLATE_SIZE, cfg.PLATE_HEIGHT, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    
    if edge_xn:
        cuts.append(Pos(-cfg.PLATE_SIZE/2,0,0) * Box(cfg.PLATE_WIDTH_FRAME, cfg.PLATE_SIZE, cfg.PLATE_HEIGHT, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    
    if edge_yp:
        cuts.append(Pos(0,cfg.PLATE_SIZE/2,0) * Box(cfg.PLATE_SIZE, cfg.PLATE_WIDTH_FRAME, cfg.PLATE_HEIGHT, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    
    if edge_yn:
        cuts.append(Pos(0,-cfg.PLATE_SIZE/2,0) * Box(cfg.PLATE_SIZE, cfg.PLATE_WIDTH_FRAME, cfg.PLATE_HEIGHT, align=(Align.CENTER, Align.CENTER, Align.MIN)))

    return _frame_inner() - cuts

@util.copy_cache
def _frame_inner_alignment():
    return Pos(0,0,cfg.PLATE_HEIGHT) * key.build_alignment_tabs()

@util.copy_cache
def _frame_inner():
    frame_inner     = _frame_inner_lattice()
    frame_alignment = _frame_inner_alignment()
    key_magnet      = Pos(0,0,cfg.PLATE_HEIGHT-cfg.KEY_MAGNET_HEIGHT) * key.build_magnet_cut()
    alignment_slots = key.build_alignment_slots()
    return frame_inner + frame_alignment - [key_magnet, alignment_slots]

@util.copy_cache
def _frame_inner_lattice():
    inner = _profile_frame_inner()
    magnet = Part() + Cylinder(radius=cfg.KEY_MAGNET_RAD+2*cfg.IDEAL_WALL, height=cfg.PLATE_HEIGHT, align=(Align.CENTER, Align.CENTER, Align.MIN))
    magnet = chamfer(magnet.edges(), length=cfg.PLATE_CHAMFER)
    return magnet + [
        extrude(inner, cfg.PLATE_SIZE/2, both=True),
        Rotation(0,0,90) * extrude(inner, cfg.PLATE_SIZE/2, both=True),
    ]

@util.copy_cache
def _profile_frame_inner():
    with BuildSketch(Plane.XZ) as profile:
        Rectangle(cfg.PLATE_WIDTH_LATTICE, cfg.PLATE_HEIGHT, align=(Align.CENTER, Align.MIN))
        chamfer(profile.vertices(), length=cfg.PLATE_CHAMFER)
    return profile.sketch

############
# # Util # #
############

def _try_get(li, y, x, d):
    if y < 0 or y >= len(li):
        return d
    if x < 0 or x >= len(li[y]):
        return d
    return li[y][x]
