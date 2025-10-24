# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



import logging

def scale(x, y, points):
    return [(x*a, y*b) for (a, b) in points]

def mirror(axis, points):
    return scale(
        -1 if "x" in axis else 1, 
        -1 if "y" in axis else 1, 
        points
    )
