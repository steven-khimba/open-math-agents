#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -r "$work"' EXIT
cp check_nine_descent.py "$work"
(cd "$work"; python3 check_nine_descent.py > nine_descent.log)
diff nine_descent.log "$work/nine_descent.log"
diff nine_descent_primes.txt "$work/nine_descent_primes.txt"
for file in replay_nine_descent check_nine_adjacent replay_nine_adjacent; do
    c++ -std=c++20 -Wall -Wextra -O3 "$file.cpp" -o "$work/$file"
    "$work/$file" < nine_descent_primes.txt > "$work/$file.log"
    diff "$file.log" "$work/$file.log"
done
for file in check_nine_short replay_nine_short; do
    python3 "$file.py" > "$work/$file.log"
    diff nine_short.log "$work/$file.log"
done
python3 - <<'PY'
from pathlib import Path
import re
def read(name):return Path(name+'.log').read_text()
a=read('check_nine_adjacent')
b=read('replay_nine_adjacent')
x=re.findall(r'(p=\d+ live=\d+) branches=\d+ rounds=(\d+)',a)
y=re.findall(r'(p=\d+ live=\d+) left=\d+ right=\d+ depth=(\d+)',b)
assert x==y and len(x)==9
assert sum(int(k) for _,k in x)*2+1==3375
assert read('nine_descent').splitlines()[1:3]==read('replay_nine_descent').splitlines()[1:3]
print("All 110 descent levels and nine graph stages match")
words=re.findall(r'count (\d+) word (\d+) p (\d+) turns (\d+) cost (\d+)',a)
assert len(words)==3
for count,w,p,turns,cost in words:
    p=int(p)
    assert int(turns)==p-1 and int(cost)==(len(w)-w.count('1'))*p
    for i in range(len(w)):
        u,v=1,0
        for t in map(int,w[i:]+w[:i]):u,v=u<<t,(v<<t)+1
        assert u%p==1 and v%p
    print("All rotations verified",count,"cycles, period",len(w),"prime",p)
assert max(int(row[-1]) for row in words)==8191
for d,m in [(143,132416),(7,9451),(77,11566)]:
    n=d-1+999999+m+59*(m+1)
    assert n<9000000
    if d==77:assert n+8661<1710000
    print("Interval upper bound",n)
PY
