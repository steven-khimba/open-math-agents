set -eu
K=$1
bits=$2
prec=$3
name="farey9-${K}-${bits}-${prec}"
exe=$(mktemp /tmp/farey9.XXXXXX)
trap 'rm -f "$exe"' EXIT
clang -O3 -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib -DK="$K" -DBITS="$bits" -DPREC="$prec" check_farey9.c -lgmp -o "$exe"
for i in 0 1 2 3; do "$exe" "$i" 4 > "$name-$i.log" & done
wait
tail -n1 "$name"-*.log
