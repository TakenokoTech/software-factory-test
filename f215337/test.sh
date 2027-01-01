#!/bin/bash
# Test add.sh
RESULT=$(./f215337/add.sh 2 3)
EXPECTED=5

if [ "$RESULT" -eq "$EXPECTED" ]; then
    echo "Test passed: 2 + 3 = 5"
    exit 0
else
    echo "Test failed: Expected $EXPECTED, got $RESULT"
    exit 1
fi
