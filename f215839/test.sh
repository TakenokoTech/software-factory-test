#!/bin/bash
EXPECTED=5
ACTUAL=$(bash f215839/add.sh 2 3)
if [ "$ACTUAL" -ne "$EXPECTED" ]; then echo "Test failed: Expected $EXPECTED, got $ACTUAL" >&2; exit 1; fi
echo "Test passed"
