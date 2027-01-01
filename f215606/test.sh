#!/bin/bash
# Test case: 2 + 3 = 5
EXPECTED=5
ACTUAL=$(bash f215606/add.sh 2 3)

if [ "$ACTUAL" -eq "$EXPECTED" ]; then
    echo "Test passed: 2 + 3 = 5"
    exit 0
else
    echo "Test failed: Expected $EXPECTED, got $ACTUAL"
    exit 1
fi
