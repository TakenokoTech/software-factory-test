-e #!/bin/bash
if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <num1> <num2>" >&2
    exit 1
fi
num1=$1
num2=$2
echo $((num1 + num2))
