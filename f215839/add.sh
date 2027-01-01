#!/bin/bash
if [ $# -ne 2 ]; then echo "Usage: $0 <a b>"; exit 1; fi
a=$1
b=$2
echo $((a + b))
