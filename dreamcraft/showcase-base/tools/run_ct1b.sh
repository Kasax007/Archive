#!/bin/bash
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; export SRV_ARGS="--world w14"
flock $SP/ref/build.lock python3 srvrun.py ct1b proto/ct1b.txt 4500M | tail -3
