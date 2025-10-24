# // Copyright 2025 Natalie Baker // Apache v2 // #

import cadquery as cq

# Types
from collections.abc import *;
from cadquery import Vector

# // addPending - Add Pending // #

def _addPending(self, obj: cq.Workplane):
    self = self.add(obj)
    self.ctx.pendingWires = obj.ctx.pendingWires.copy()
    self.ctx.pendingEdges = obj.ctx.pendingEdges.copy()
    return self

cq.Workplane.addPending = _addPending


# // tryUnion - Attempts to union // #

def _tryUnion(self, 
    toUnion: cq.Workplane | cq.Solid | cq.Compound | None = None, 
    clean: bool = True, 
    glue: bool = False, 
    tol: float | None = None
):
    if isinstance(toUnion, cq.Workplane):
        if len(toUnion.all()) <= 0:
            return self
    
    return self.union(toUnion, clean, glue, tol)

cq.Workplane.tryUnion = _tryUnion


# // tryCut - Attempts to cut // #

def _tryCut(self, 
    toCut: cq.Workplane | cq.Solid | cq.Compound, 
    clean: bool = True, 
    tol: float | None = None
):
    if isinstance(toCut, cq.Workplane):
        if len(toCut.all()) <= 0:
            return self
    
    return self.cut(toCut, clean, tol)

cq.Workplane.tryCut = _tryCut
