#!/bin/bash
# Test case: 2 + 3 = 5
EXPECTED_SUM=5
NUM1=2
NUM2=3

# Execute the script and capture output
RESULT=$(bash software-factory-test/f181352/add.sh "$NUM1" "$NUM2")
EXIT_CODE=$?

if [ $EXIT_CODE -ne 0 ]; then
    echo "Error: add.sh failed with exit code $EXIT_CODE."
    exit 1
fi

if [ "$RESULT" != "$EXPECTED_SUM" ]; then
    echo "Test failed: Expected $EXPECTED_SUM, got $RESULT"
    exit 1
fi

echo "Test passed: 2 + 3 = 5"
exit 0
