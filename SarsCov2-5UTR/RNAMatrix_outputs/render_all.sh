#!/bin/bash
for f in dot_files/*.dot; do
    neato -Tpng "$f" -o "rendered/$(basename "${f%.dot}").png"
done
echo "done rendering all graphs"