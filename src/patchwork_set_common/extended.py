# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



# The extended set has full support, but contains less-used pieces.
#
# Really this division is mostly about development speed. Compiling
# the base set takes ~20s, if the extended set is built too then it
# takes ~70s. 

import sys

from build123d import *

import patchwork_util  as pwu
import patchwork_parts as pwp

pwu.setup_logging(sys.argv[1] if len(sys.argv) > 1 else None)

pwu.export_part('common/base', 'plate_1x2', pwp.plate.build([
    [True,True],
]))

pwu.export_part('common/base', 'plate_1x3', pwp.plate.build([
    [True,True,True],
]))

pwu.export_part('common/extended', 'plate_1x4', pwp.plate.build([
    [True,True,True,True],
]))

pwu.export_part('common/extended', 'plate_1x5', pwp.plate.build([
    [True,True,True,True,True],
]))

pwu.export_part('common/extended', 'plate_2x3', pwp.plate.build([
    [True, True, True,],
    [True, True, True,],
]))

pwu.export_part('common/extended', 'plate_2x4', pwp.plate.build([
    [True, True, True, True,],
    [True, True, True, True,],
]))

pwu.export_part('common/extended', 'plate_2x5', pwp.plate.build([
    [True, True, True, True, True,],
    [True, True, True, True, True,],
]))

pwu.export_part('common/extended', 'plate_3x4', pwp.plate.build([
    [True, True, True, True,],
    [True, True, True, True,],
    [True, True, True, True,],
]))

pwu.export_part('common/extended', 'plate_3x5', pwp.plate.build([
    [True, True, True, True, True,],
    [True, True, True, True, True,],
    [True, True, True, True, True,],
]))

pwu.export_part('common/base', 'plate_4x4', pwp.plate.build([
    [True, True, True, True,],
    [True, True, True, True,],
    [True, True, True, True,],
    [True, True, True, True,],
]))

pwu.export_part('common/extended', 'plate_4x5', pwp.plate.build([
    [True, True, True, True, True,],
    [True, True, True, True, True,],
    [True, True, True, True, True,],
    [True, True, True, True, True,],
]))

pwu.export_part('common/extended', 'plate_5x5', pwp.plate.build([
    [True, True, True, True, True,],
    [True, True, True, True, True,],
    [True, True, True, True, True,],
    [True, True, True, True, True,],
    [True, True, True, True, True,],
]))

