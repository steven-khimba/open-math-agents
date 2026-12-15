"""Read-only validation of cap-13 checkpoint identity and coverage, run at research root."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import sys,json
sys.path.insert(0,'experiments')
import h2_3e19_charge_replay as drv
base=Path('.cache_hargrave/h2-charge')
digest=sha256((base/'deep-full').read_bytes()).digest()
assert digest.hex()=='a513732699e974e1bc124801ab4c4953253c65a1840860a22eb58e658768c273'
upper=Fraction(3**14,2**22)
target=upper/(1+Fraction(1,2**257))/(1+Fraction(2,2**224))
states=list(drv.prefix_states(4095,13,target,upper,terminal_is_seed=False))
assert len(states)==82478
bounds=[(2**e,m) for e,m in [(38,8),(50,9),(64,10),(96,11)]]
covered=visits=unresolved=chunks=0
missing=[]
for lo in range(0,len(states),25):
    hi=min(lo+25,len(states))
    data=drv.native_input(states[lo:hi],2**82-1,2**82-1,target,0,False,13,bounds,upper)
    name=f'{lo}-{hi}-{sha256(digest+data.encode()).hexdigest()}.json'
    path=base/'deep-cap13'/name
    if not path.exists():
        if missing and missing[-1][1]==lo:missing[-1][1]=hi
        else:missing.append([lo,hi])
        continue
    a,b,c=json.loads(path.read_text())
    assert all(type(z)==int and z>=0 for z in [a,b,c]) and a>=hi-lo
    chunks+=1;visits+=a;unresolved+=b;covered+=hi-lo
print('validated chunks',chunks,'prefixes',covered,'of',len(states),'visits',visits,'unresolved',unresolved)
print('missing ranges',missing)
print('cap 13', 'INCOMPLETE' if missing else 'UNRESOLVED' if unresolved else 'all checkpoints closed')
