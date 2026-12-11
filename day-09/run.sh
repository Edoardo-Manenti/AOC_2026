#!/bin/bash

case "$1" in
    -h|--help)
        echo "Usage: $0 [test]"
        exit 1
        ;;
    *)
        python -m aoc
        ;;
esac

