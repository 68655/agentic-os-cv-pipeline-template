#!/bin/bash
# Entry point: ./run.sh <job link or pasted ad> [more links...]
# One argument = single job; several = batch. Opens Claude Code in this folder with the pipeline.
cd "$(dirname "$0")" || exit 1
[ $# -eq 0 ] && { echo "Usage: ./run.sh <job link> [job link ...]"; exit 1; }
exec claude "/cv-pipeline $*"
