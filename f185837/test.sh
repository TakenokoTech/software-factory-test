#!/bin/bash
# Test case 1: 2 + 3 = 5
EXPECTED_SUM=5
OUTPUT=$(bash f185837/add.sh 2 3)
if [ "$OUTPUT" != "$EXPECTED_SUM" ]; then
    echo "Test 1 failed: Expected $EXPECTED_SUM, got $OUTPUT" >&2
    exit 1
fi

# Test case 2: 10 + 20 = 30
EXPECTED_SUM=30
OUTPUT=$(bash f185837/add.sh 10 20)
if [ "$OUTPUT" != "$EXPECTED_SUM" ]; then
    echo "Test 2 failed: Expected $EXPECTED_SUM, got $OUTPUT" >&2
    exit 1
fi

# Test case 3: Basic check for negative numbers - 5 + (-3) = 2
EXPECTED_SUM=2
OUTPUT=$(bash f185837/add.sh 5 -3)
if [ "$OUTPUT" != "$EXPECTED_SUM" ]; then
    echo "Test 3 failed: Expected $EXPECTED_SUM, got $OUTPUT" >&2
    exit 1
fi

exit 0

