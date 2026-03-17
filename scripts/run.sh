#!/bin/bash
# Simple Docker runner for warranty-checker

set -e

IMAGE="warranty-checker"
COMMAND="${@:-warranty.py --help}"

# Build image if it doesn't exist
if ! docker images --quiet $IMAGE >/dev/null 2>&1; then
    echo "Building image..."
    docker build -t $IMAGE .
fi

# Run container
docker run --rm -v $(pwd):/app $IMAGE $COMMAND
