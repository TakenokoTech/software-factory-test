#!/bin/bash
INPUT1=2
INPUT2=3
EXPECTED_SUM=5

# Run the script and capture output
ACTUAL_SUM=$(bash f190537/add.sh $INPUT1 $INPUT2)

# Check if the output matches the expected sum
if [ "$ACTUAL_SUM" = "$EXPECTED_SUM" ]; then
    echo "Test passed: $INPUT1 + $INPUT2 = $EXPECTED_SUM"
    exit 0
else
    echo "Test failed: Expected $EXPECTED_SUM, but got $ACTUAL_SUM"
    exit 1
fi
