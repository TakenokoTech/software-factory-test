#!/bin/bash
# Test setup
EXPECTED_RESULT=5
INPUT1=2
INPUT2=3
RESULT=$(bash f182144/add.sh)

if [ "$RESULT" = "$EXPECTED_RESULT" ]; then
  echo "Test passed"
  exit 0
else
  echo "Test failed: Expected , Got "
  exit 1
fi
