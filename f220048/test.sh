#!/bin/bash
# f220048/test.sh
# Test case 1: 2 + 3 = 5
EXPECTED=5
RESULT=$(./f220048/add.sh 2 3)

if [ "$RESULT" -ne "$EXPECTED" ]; then
    echo "Test failed: Expected $EXPECTED, got $RESULT"
    exit 1
fi

# Test case 2: 10 + 20 = 30
EXPECTED=30
RESULT=$(./f220048/add.sh 10 20)

if [ "$RESULT" -ne "$EXPECTED" ]; then
    echo "Test failed: Expected $EXPECTED, got $RESULT"
    exit 1
fi

echo "All tests passed."
exit 0

