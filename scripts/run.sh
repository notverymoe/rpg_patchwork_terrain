#!/bin/sh

# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



SCRIPT_DIR="$(dirname "$(realpath $0)")";
ROOT_DIR="$(realpath ${SCRIPT_DIR}/../)"

SRC_DIR="$(realpath ${ROOT_DIR}/src/)"
MAMBA_DIR="$(realpath ${ROOT_DIR}/mamba/)"

if [ -z "${CONDA_PREFIX}" ] || [[ "$(realpath ${CONDA_PREFIX})" != "$(realpath ${MAMBA_DIR}/env/)" ]]
then
    echo $'\e[31m[run]\e[0m Error: Mamba environment not setup, please source mamba/mamba-env.rc'
else
    echo $'\e[32m[run]\e[0m Executing: python '"$@"
    PYTHONPATH="${PYTHONPATH}:${SRC_DIR}" python "$@"
    if [[ $? -eq 0 ]]
    then
        echo $'\e[32m[run]\e[0m Command exited.'
    else
        echo $'\e[31m[run]\e[0m Command exited with non-zero return value: '"$?"
    fi
fi