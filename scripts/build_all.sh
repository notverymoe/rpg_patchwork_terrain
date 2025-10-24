# /bin/bash
# // Copyright 2025 Natalie Baker // Apache v2 // #

shopt -s nullglob dotglob

if [ $# -le 1 ]
then
    ROOT_DIR="$(pwd)";
    CORES="$(nproc)";
    CORES="$(( CORES/4 ))";
    CORES="$(( CORES < 1 ? 1 : CORES ))";

    rm -rf out/;
    cd sets/;

    echo "[BUILD][INFO]: Running with ${CORES} threads";

    for d in */
    do 
        echo "[BUILD][INFO]: Processing '${d%/}'";
        cd ${d};

        ls -w1 *.py | xargs -n1 --max-procs=$CORES sh ../../scripts/build_all.sh $ROOT_DIR $d ${1:-stl};

        cd ../;
    done

else
    if [[ $4 != _* ]]
    then
        cd $1
        python ./scripts/build.py "$2${4%.*}" $3;
    fi
fi
