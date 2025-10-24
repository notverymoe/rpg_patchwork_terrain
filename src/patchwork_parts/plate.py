# // Copyright 2025 Natalie Baker // Apache v2 // #

import math

import cadquery as cq

import patchwork_ext
import patchwork_cfg as cfg

import patchwork_parts.key  as key
import patchwork_parts.lock as lock

def try_get(li, y, x, d):
    if y < 0 or y >= len(li):
        return d
    if x < 0 or x >= len(li[y]):
        return d
    return li[y][x]


def build_map(
    map = [
        [True, True, True,],
        [True, True, True,],
        [True, True, True,],
    ]
):
    result = cq.Workplane()
    for y, row in enumerate(map):
        for x, hasTile in enumerate(row):
            if hasTile:
                result = result.union(
                    build_single_frame(
                        x_p = not try_get(map, y,   x+1, False),
                        y_p = not try_get(map, y+1, x,   False),
                        x_n = not try_get(map, y,   x-1, False),
                        y_n = not try_get(map, y-1, x,   False),
                    ).translate([x*cfg.PLATE_SIZE, y*cfg.PLATE_SIZE])
                )

    result = result.tryUnion(build_outer_joins(map))
    result = result.faces(">Z or <Z").chamfer(cfg.PLATE_CHAMFER)

    for y, row in enumerate(map):
        for x, hasTile in enumerate(row):
            if hasTile:
                result = (
                    result
                        .cut(
                            build_frame_inner_cut()
                                .translate([x*cfg.PLATE_SIZE, y*cfg.PLATE_SIZE,0])
                        )
                        .tryCut(
                            build_outer_cuts(
                                x_p = not try_get(map, y,   x+1, False),
                                y_p = not try_get(map, y+1, x,   False),
                                x_n = not try_get(map, y,   x-1, False),
                                y_n = not try_get(map, y-1, x,   False),
                            ).translate([x*cfg.PLATE_SIZE, y*cfg.PLATE_SIZE, 0])
                        )
                        .union(
                            key.build_alignment(
                                cfg.KEY_ALIGNMENT_OFFSET,
                                cfg.KEY_ALIGNMENT_WIDTH,
                            ).translate([x*cfg.PLATE_SIZE, y*cfg.PLATE_SIZE, cfg.PLATE_HEIGHT])
                        )
                )

    return result

def build_single_frame(
    x_p = True,
    y_p = True,
    x_n = True,
    y_n = True,
):
    return (
        build_frame_inner()
            .union(build_outer(x_p, y_p, x_n, y_n))
    )

def build_single(
    x_p = True,
    y_p = True,
    x_n = True,
    y_n = True
):
    return (
        build_single_frame(x_p, y_p, x_n, y_n)
            .cut(build_frame_inner_cut())
            .cut(build_outer_cuts(x_p, y_p, x_n, y_n))
            .union(
                key.build_alignment(
                    cfg.KEY_ALIGNMENT_OFFSET,
                    cfg.KEY_ALIGNMENT_WIDTH,
                ).translate([0,0,cfg.PLATE_HEIGHT])
            )
    )

def build_frame_inner():
    return (
        cq.Workplane()
            .rect(cfg.PLATE_WIDTH_LATTICE, cfg.PLATE_SIZE)
            .rect(cfg.PLATE_SIZE, cfg.PLATE_WIDTH_LATTICE)
            .circle(cfg.KEY_MAGNET_DIA/2+2*cfg.IDEAL_WALL)
            .extrude(cfg.PLATE_HEIGHT)
    )

def build_frame_inner_cut():
    return (
        cq.Workplane()
            .union(
                key.build_alignment(
                    cfg.KEY_ALIGNMENT_OFFSET,
                    cfg.KEY_ALIGNMENT_WIDTH,
                    cfg.KEY_ALIGNMENT_WIDTH_TOLERANCE,
                    cfg.KEY_ALIGNMENT_PROFILE_TOLERANCE
                )
            )
            .union(
                build_magnet_cut()
                    .translate([0,0,cfg.PLATE_HEIGHT-cfg.KEY_MAGNET_HEIGHT])
            )
    )

def build_outer_joins(map):
    result = cq.Workplane()

    for y in range(1,len(map)):
        for x in range(1,len(map[y])):
            
            solid_pxpy = map[y  ][x  ]
            solid_pxny = map[y-1][x  ]
            solid_nxpy = map[y  ][x-1]
            solid_nxny = map[y-1][x-1]

            connect = (
                    ((    solid_pxpy and    solid_nxny) and (not solid_pxny or not solid_nxpy)) 
                 or ((not solid_pxpy or not solid_nxny) and (    solid_pxny and    solid_nxpy))
            )
            
            if connect:
                count = sum([solid_pxpy, solid_pxny, solid_nxpy, solid_nxny])

                join = (
                    cq.Workplane()
                        .rect(cfg.PLATE_WIDTH_FRAME*2, cfg.PLATE_WIDTH_FRAME*2, centered=True)
                        .extrude(cfg.PLATE_HEIGHT)
                        .edges("|Z")
                        .fillet(cfg.PLATE_WIDTH_FRAME/2)
                )

                join_cut = (
                    cq.Workplane()
                        .rect(cfg.PLATE_SIZE, cfg.PLATE_SIZE, centered=False)
                        .extrude(cfg.PLATE_HEIGHT)
                )

                if count <= 2:
                    join_cut = join_cut.edges("|Z").fillet(cfg.PLATE_WIDTH_FRAME)

                if not solid_pxpy: 
                    join = join.cut(join_cut)

                if not solid_nxpy: 
                    join = join.cut(join_cut.rotate([0,0,0], [0,0,1], 90))

                if not solid_nxny: 
                    join = join.cut(join_cut.rotate([0,0,0], [0,0,1], 180))

                if not solid_pxny:
                    join = join.cut(join_cut.rotate([0,0,0], [0,0,1], 270))

                result = result.union(join.translate([
                    (x-0.5)*cfg.PLATE_SIZE, 
                    (y-0.5)*cfg.PLATE_SIZE, 
                    0.0
                ]))
    return result

def build_outer(
    x_p = True,
    y_p = True,
    x_n = True,
    y_n = True,
):
    if not x_p and not y_p and not x_n and not y_n:
        return None

    edge = build_outer_edge()
    result = cq.Workplane()
    if (y_p):
        result = result.union(edge)
    if (x_n):
        result = result.union(edge.rotate([0,0,0], [0,0,1], 90))
    if (y_n):
        result = result.union(edge.rotate([0,0,0], [0,0,1], 180))
    if (x_p):
        result = result.union(edge.rotate([0,0,0], [0,0,1], 270))
    
    result = result.union(build_outer_corner(x_p, y_p,   0))
    result = result.union(build_outer_corner(x_n, y_p,  90))
    result = result.union(build_outer_corner(x_n, y_n, 180))
    result = result.union(build_outer_corner(x_p, y_n, 270))

    return result

def build_outer_cuts(
    x_p = True,
    y_p = True,
    x_n = True,
    y_n = True,
):
    edge = build_outer_edge_cut()
    result = cq.Workplane()
    if (y_p):
        result = result.union(edge)
    if (x_n):
        result = result.union(edge.rotate([0,0,0], [0,0,1], 90))
    if (y_n):
        result = result.union(edge.rotate([0,0,0], [0,0,1], 180))
    if (x_p):
        result = result.union(edge.rotate([0,0,0], [0,0,1], 270))

    return result

def build_outer_edge():
    return (
        cq.Workplane()
            .rect(cfg.PLATE_SIZE-2*cfg.PLATE_WIDTH_FRAME, cfg.PLATE_WIDTH_FRAME)
            .extrude(cfg.PLATE_HEIGHT)
            .translate([0,cfg.PLATE_SIZE/2-cfg.PLATE_WIDTH_FRAME/2])
    )

def build_outer_edge_cut():
    slot = lock.build_slot()
    return (
        cq.Workplane()
            .union(slot.translate([-cfg.PLATE_SIZE/4, cfg.LOCK_DEPTH/2, cfg.PLATE_HEIGHT/2]))
            .union(slot.translate([ cfg.PLATE_SIZE/4, cfg.LOCK_DEPTH/2, cfg.PLATE_HEIGHT/2]))
            .translate([0,cfg.PLATE_SIZE/2-cfg.PLATE_WIDTH_FRAME/2])
    )


def build_outer_corner(a=True, b=True, angle=0):
    if (a and b):
        return (
            cq.Workplane()
                .rect(cfg.PLATE_WIDTH_FRAME, cfg.PLATE_WIDTH_FRAME)
                .extrude(cfg.PLATE_HEIGHT)
                .edges("|Z and >X and >Y")
                .fillet(cfg.PLATE_WIDTH_FRAME/2)
                .translate([
                    cfg.PLATE_SIZE/2-cfg.PLATE_WIDTH_FRAME/2, 
                    cfg.PLATE_SIZE/2-cfg.PLATE_WIDTH_FRAME/2, 
                    0
                ])
                .rotate([0,0,0], [0,0,1], angle)
        )
    elif (a or b):
        return (
            cq.Workplane()
                .rect(cfg.PLATE_WIDTH_FRAME, cfg.PLATE_WIDTH_FRAME)
                .extrude(cfg.PLATE_HEIGHT)
                .translate([
                    cfg.PLATE_SIZE/2-cfg.PLATE_WIDTH_FRAME/2, 
                    cfg.PLATE_SIZE/2-cfg.PLATE_WIDTH_FRAME/2, 
                    0
                ])
                .rotate([0,0,0], [0,0,1], angle)
        )
    else:
        return None

def build_magnet_cut():
    return (
        cq.Workplane()
            .circle(cfg.KEY_MAGNET_DIA/2)
            .extrude(cfg.KEY_MAGNET_HEIGHT)

            .moveTo()
            .rect(cfg.KEY_MAGNET_DIA*2, cfg.KEY_MAGNET_DIA*0.7)
            .extrude(cfg.KEY_MAGNET_HEIGHT)
            .rotate([0,0,0],[0,0,1],45)

            .edges("|Z")
            .fillet(cfg.IDEAL_WALL/2)
    )


if (__name__ == '__cq_main__'):
    show_object(build_map())

if (__name__ == '__main__'):
    build_map()