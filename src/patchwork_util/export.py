# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



import os

import build123d as bd

PATH_OUTPUT = os.path.abspath(os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../out/"))

# Exports the provided part in both stl and 3mf.
# It would be output in the "out/<stl/3mf>/<category>/" directory with the given name.
# It will attempt to create the needed directories, and will overwrite existing files.
# Ensure that you extract the part from the builder like so: `builder.part`
def export_part(category, name, shape):
    path_stl = os.path.join(PATH_OUTPUT, "stl", category, f"{name}.stl")
    os.makedirs(os.path.dirname(path_stl), exist_ok=True)

    path_3mf = os.path.join(PATH_OUTPUT, "3mf", category, f"{name}.3mf")
    os.makedirs(os.path.dirname(path_3mf), exist_ok=True)

    exporter = bd.Mesher()
    exporter.add_shape(shape)
    exporter.write(path_stl)
    exporter.write(path_3mf)

# Exports the sketch using `export_part` by extruding the sketch.
# Useful for debugging.
def export_sketch_3d(category, name, shape, thickness = 1):
    export_part(category, name, bd.extrude(shape, thickness))