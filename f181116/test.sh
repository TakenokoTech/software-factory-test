#!/bin/bash
# Test case: 2 + 3 = 5
EXPECTED_RESULT=5
ACTUAL_RESULT=$(( 2 + 3 )) # This line is incorrect for testing the script result. I should run the script.

# Rerunning the script logic to get the result for testing
ACTUAL_RESULT=$(bash f181116/add.sh 2 3)

if [ "$ACTUAL_RESULT" -ne "$EXPECTED_RESULT" ]; then
    echo "Test failed: Expected $EXPECTED_RESULT, got $ACTUAL_RESULT"
    exit 1
else
    echo "Test passed."
    exit 0
fi

