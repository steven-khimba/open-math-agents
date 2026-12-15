"""Verify the frozen input/output identities for the cap-13 order sublemma."""
from pathlib import Path
import hashlib, re
here=Path(__file__).resolve().parent
def check():
    assert __debug__
    for line in (here/'orders.sha256').read_text().splitlines():
        digest,name=line.split('  ')
        assert hashlib.sha256((here/name).read_bytes()).hexdigest()==digest,name
    assert (here/'partial-collisions.log').read_text().strip()=='Verified 118 index certificates'
    assert 'Verified a=1..256:' in (here/'finite.log').read_text()
    assert (here/'python200.log').read_text().splitlines()==[f'Height {t}: 0 candidates []' for t in range(200,222)]
    excluded=set()
    for name,start,end in [('orders.log',195,221),('orders-closure.log',192,194),('orders-extra.log',190,191),('height189.log',189,189),('height188.log',188,188)]:
        lines=(here/name).read_text().splitlines()
        assert len(lines)==end-start+1
        for line,t in zip(lines,range(end,start-1,-1)):
            n=len(range(2 if t%2 else 1,2**(222-t),3))
            match=re.fullmatch(fr'height {t} eligible {n} tested (\d+) hits 0',line)
            assert match and 0<=int(match[1])<=n
            excluded.add(t)
    return excluded
