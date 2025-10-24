# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



# This file outputs some internally used parts/sketches for debugging purposes

import sys

from build123d import *

import patchwork_util  as pwu
import patchwork_parts as pwp

pwu.setup_logging(sys.argv[1] if len(sys.argv) > 1 else None)

pwu.export_part('debug', 'common/key',  pwp.key.build_alignment())

pwu.export_part('debug', 'common/slot', pwp.lock.build_slot())

pwu.export_sketch_3d('debug', 'common/tile_cut_magnet', pwp.key.build_magnet_cut_profile())

pwu.export_sketch_3d('debug', 'common/tile_cut_inner', pwp.tile._profile_cut_inner())

pwu.export_part('debug', 'common/frame_outer', pwp.plate._frame_outer_side())
pwu.export_part('debug', 'common/frame_inner', pwp.plate._frame_inner())
pwu.export_sketch_3d('debug', 'common/frame_inner_profile', pwp.plate._profile_frame_inner())

for x_p in [True, False]:
    for x_n in [True, False]:
        for y_p in [True, False]:
            for y_n in [True, False]:
                if x_p or y_p or x_n or y_n:
                    pwu.export_part('common/debug', f'frame_part_xp{int(x_p)}_xn{int(x_n)}_yp{int(y_p)}_yn{int(y_n)}', pwp.plate._frame_outer(x_p, y_p, x_n, y_n))

pwu.export_part('common/debug', 'plate_3x3_hole', pwp.plate.build([
    [True, True,  True,],
    [True, False, True, ],
    [True, True,  True, ],
]))

pwu.export_part('common/debug', 'plate_2x2_checker', pwp.plate.build([
    [False, True,  ],
    [True,  False, ],
]))

pwu.export_part('common/debug', 'plate_3x2_checker', pwp.plate.build([
    [True, False, True,  ],
    [True, True,  False, ],
]))

pwu.export_part('common/debug', 'plate_3x3_checker', pwp.plate.build([
    [True, True,  False,],
    [True, False, True, ],
    [True, True,  True, ],
]))