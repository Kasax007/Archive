#!/bin/bash
# lim.sh MB command…: runs a small calculation with a hard memory limit and low priority, so that it can never push a test server or client out of memory
export BASE_PROCS=1   # the limit counts per process: no worker pools
m=$1; shift; ulimit -v $((m*1024)); exec nice -n 10 "$@"
