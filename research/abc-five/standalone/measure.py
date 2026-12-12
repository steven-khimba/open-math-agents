"""Measure the union of original source ranges. This does not produce standalone code."""
from pathlib import Path
import collections,json,sys,re
data=Path(sys.argv[1] if len(sys.argv)>1 else 'dependencies.tsv')
byfile=collections.defaultdict(set)
absent=0
for line in data.read_text().splitlines():
    mod,loc,name=line.split('\t',2)
    locs=byfile[mod]
    if loc=='-':absent+=1
    else:locs.add(tuple(int(i) for i in re.split('[:-]',loc)))
size=full=0
for mod,locs in byfile.items():
    text=Path(mod.replace('.','/')+'.lean').read_text()
    full+=len(text.encode())
    idx=[0]
    for line in text.splitlines(True):idx.append(idx[-1]+len(line))
    prev=0
    for a,b,c,d in sorted(locs):
        start=max(prev,idx[a-1]+b)
        end=idx[c-1]+d
        if end>start:size+=len(text[start:end].encode())
        prev=max(prev,end)
print(json.dumps(dict(constants=len(data.read_text().splitlines()),modules=len(byfile),without_ranges=absent,full_module_bytes=full,union_range_bytes=size),indent=2))
