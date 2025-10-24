#!/usr/bin/env python
# // Copyright 2025 Natalie Baker // Apache v2 // #

# Usage: ./scripts/build.py <SET ITEM> [FORMAT] [OUTPUT SUBDIR]
# Example: ./scripts/build.py base/hello 3mf base/subdir/

import sys
import os

PATH_PROJECT = os.path.abspath(os.path.join(os.path.dirname(os.path.realpath(__file__)), "../"))
PATH_MODULES = os.path.join(PATH_PROJECT, "src/")
PATH_SETS    = os.path.join(PATH_PROJECT, "sets/")
PATH_OUTPUT  = os.path.join(PATH_PROJECT, "out/")

# Setup Path
sys.path.append(PATH_MODULES)

def process(set_item, format, output_dir):
    # Arguments
    model_base_directory, model_base_name = os.path.split(set_item)
    model_path_source      = os.path.abspath(os.path.join(PATH_SETS, model_base_directory, model_base_name + ".py"))
    model_output_directory = os.path.abspath(os.path.join(PATH_OUTPUT, output_dir or model_base_directory))

    model_output_format = format or "stl"

    # Load CQGI
    import cadquery.cqgi as cqgi
    import cadquery as cq

    # Execute Model


    model = cqgi.parse(open(model_path_source).read())
    build_result = model.build()

    # Save Result
    if build_result.success:
        for i, result in enumerate(build_result.results):
            model_output_name = result.options.get("name", f"{model_base_name}_{i}" if len(build_result.results) != 1 else model_base_name )
            model_output_path = os.path.join(model_output_directory, f"{model_output_name}.{model_output_format}")
            print(f"[BUILD][INFO]: Writing '{set_item}' output to '{os.path.relpath(model_output_path)}'")

            os.makedirs(os.path.dirname(model_output_path), exist_ok=True)
            cq.exporters.export(result.shape, model_output_path, tolerance=0.01, angularTolerance=0.1)
    else:
        print(f"[BUILD][ERROR]: {build_result.exception}")

if (__name__ == '__main__'):
    pargv = [*sys.argv, None, None]
    process(pargv[1], pargv[2], pargv[3])