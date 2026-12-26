#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
c++ -std=c++20 -Wall -Wextra -O3 check_one_five.cpp -o "$work/build"
c++ -std=c++20 -Wall -Wextra -O3 lift_one_five.cpp -o "$work/lift"
"$work/build" "$work/31"
prev=31
for q in 37 41 43
do
    echo "prime $q"
    "$work/lift" "$work/$prev" "$q" "$work/$q"
    rm "$work/$prev"
    prev=$q
done
