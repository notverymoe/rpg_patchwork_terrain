# // Copyright 2025 Natalie Baker // Apache v2 // #

import cadquery as cq

# Types
from collections.abc import *;
from cadquery import Vector

# // Polyface - Autoclosed Polyline // #

def _polyface(self, listOfXYTuple: Sequence[tuple[float, float] | tuple[float, float, float] | Vector], forConstruction: bool = False, includeCurrent: bool = False):
    return self.polyline(listOfXYTuple, forConstruction, includeCurrent).close()

cq.Workplane.polyface = _polyface

# // rrect - Rounded Rect // #

def _rectRound(self, radius: float, xLen: float, yLen: float, centered: bool | tuple[bool, bool] = True, forConstruction: bool = False):
    if radius >= xLen and radius >= yLen and xLen == yLen:
        return self.ellipse(xLen, yLen)
    elif 2*radius >= xLen and xLen < yLen:
        return self.slot2D(yLen, xLen, 90)
    elif 2*radius >= yLen and yLen < xLen:
        return self.slot2D(xLen, yLen, 0)
    else:
        return (self
            .rect(
                xLen-2*radius,
                yLen-2*radius,
                centered,
                forConstruction
            )
            .offset2D(radius)
        )

cq.Workplane.rectRound = _rectRound

