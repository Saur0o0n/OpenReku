#!/bin/bash
export TMPDIR="$PWD" HOME="$PWD/home" XDG_CONFIG_HOME="$PWD/home" XDG_CACHE_HOME="$PWD/home"
mkdir -p out
orca-slicer --datadir "$PWD/home" --debug 1 --outputdir "$PWD/out" "$@" >report.log 2>&1
rc=$?
tail -c 680 report.log;exit $rc
