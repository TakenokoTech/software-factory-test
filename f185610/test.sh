-e #!/bin/bash
TEST_SCRIPT="./add.sh"
EXPECTED_OUTPUT=5
NUM1=2
NUM2=3

# Run the test script and capture output
OUTPUT=$($TEST_SCRIPT $NUM1 $NUM2)
EXIT_CODE=$?

# Check if the output matches
if [ "$OUTPUT" -ne "$EXPECTED_OUTPUT" ]; then
    echo "Test failed: Expected $EXPECTED_OUTPUT, but got $OUTPUT"
    exit 1
fi

# Check if the script executed successfully (exit code 0 means success here)
if [ "$EXIT_CODE" -ne 0 ]; then
    echo "Test failed: add.sh did not exit with code 0"
    exit 1
fi

echo "Test passed."
exit 0
