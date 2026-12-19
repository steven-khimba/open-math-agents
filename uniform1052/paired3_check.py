"""Reproduce the candidate stream and the three interleaved binary searches."""
from paired3_filter import filter_cases
from paired3_tail import Q,upper
from pathlib import Path
import subprocess,sys
if not __debug__:raise RuntimeError('Assertions required')
upper()
lines=[f'{q} {h}\n'.encode() for q,h in filter_cases(Q)]
assert len(lines)==43144
states=0
largest=0
for i in range(3):
    part=lines[i::3]
    result=subprocess.run([sys.argv[1]],input=b''.join(part),capture_output=True,check=True)
    words=result.stdout.decode().split()
    assert len(words)==6 and words[::2]==['cases','states','maxH'],words
    assert int(words[1])==len(part)
    states+=int(words[3])
    largest=max(largest,int(words[5]))
    print(*words,flush=True)
print('cases',len(lines),'states',states,'maxH',largest)
