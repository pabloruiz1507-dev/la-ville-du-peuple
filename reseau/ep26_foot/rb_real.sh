#!/bin/bash
until grep -q "^sieste REBUILT" /tmp/w/builds.done; do sleep 5; done
/tmp/w/build.sh real && echo "real REBUILT $(date +%T)" >> /tmp/w/builds.done
