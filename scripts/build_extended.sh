#!/bin/sh

# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



SCRIPT_DIR="$(dirname "$(realpath $0)")";
ROOT_DIR="$(realpath ${SCRIPT_DIR}/../)"

OUT_DIR="$(realpath ${ROOT_DIR}/out/)"

rm -rf $OUT_DIR
$SCRIPT_DIR/run.sh -m patchwork_set_common.extended "$@"