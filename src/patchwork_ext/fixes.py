# // Copyright 2025 Natalie Baker // Apache v2 // #

import cadquery as cq

# Types
from collections.abc import *;
from cadquery import Vector

# // Mirror - Patch Bug with not resetting firstPoint // #

def _mirrorCustomX(self):
    self = self._oldMirrorX()
    self.ctx.firstPoint = None
    return self

def _mirrorCustomY(self):
    self = self._oldMirrorY()
    self.ctx.firstPoint = None
    return self

if not hasattr(cq.Workplane, '_oldMirrorX'):
    cq.Workplane._oldMirrorX = cq.Workplane.mirrorX
    cq.Workplane.mirrorX = _mirrorCustomX

if not hasattr(cq.Workplane, '_oldMirrorY'):
    cq.Workplane._oldMirrorY = cq.Workplane.mirrorY
    cq.Workplane.mirrorY = _mirrorCustomY
