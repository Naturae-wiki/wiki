#!/bin/bash
# usage: check.sh <page-id> [...]  validate these pages; render their figures to /home/user/work/png
cd /home/user/wiki; V=$(mktemp)
python3 scripts/validate.py > $V 2>&1
python3 /home/user/work/check.py $V "$@"; rm -f $V
