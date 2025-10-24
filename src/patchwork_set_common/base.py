# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



# The base set contains pieces that should be useful en masse

import sys

from build123d import *

import patchwork_util  as pwu
import patchwork_parts as pwp

pwu.setup_logging(sys.argv[1] if len(sys.argv) > 1 else None)

pwu.export_part('common/base', 'clip', pwp.lock.build_clip())
pwu.export_part('common/base', 'tile', pwp.tile.build())

pwu.export_part('common/base', 'plate_1x1', pwp.plate.build([
    [True,],
]))

pwu.export_part('common/base', 'plate_2x2', pwp.plate.build([
    [True, True,],
    [True, True,],
]))

pwu.export_part('common/base', 'plate_3x3', pwp.plate.build([
    [True, True, True,],
    [True, True, True,],
    [True, True, True,],
]))


