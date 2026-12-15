"""Reconstruct cap 13 by endpoint trees and bind its forward order to request hashes."""
import sys
import json
from hashlib import sha256
from pathlib import Path
from fractions import Fraction
sys.path.insert(0,'experiments')
from h2_3e19_phase2_reverse_prefix import reverse_prefixes
from h2_3e19_charge_replay import prefix_states,native_input
u=Fraction(4782969,4194304)
t=u*Fraction(2**257,2**257+1)*Fraction(2**224,2**224+2)
forward=list(prefix_states(4095,13,t,u))
reverse=reverse_prefixes(13,t,u,True)
assert len(set(forward))==len(forward)==len(reverse)==82478
assert set(forward)==set(reverse)
print('Exactly matching forward and reverse forests, remaining charges and abundances.')
data=Path('.cache_hargrave/h2-charge')
binary=sha256((data/'deep-full').read_bytes()).digest()
assert binary.hex()=='a513732699e974e1bc124801ab4c4953253c65a1840860a22eb58e658768c273'
names=[]
for lo in range(0,len(forward),25):
    hi=min(lo+25,len(forward))
    request=native_input(forward[lo:hi],2**82-1,2**82-1,t,0,False,13,
        [(2**38,8),(2**50,9),(2**64,10),(2**96,11)],u)
    names.append(f'{lo}-{hi}-{sha256(binary+request.encode()).hexdigest()}.json')
out=data/'ten-cap13-requests.txt'
out.write_text(''.join(name+'\n' for name in names))
print('Expected chunks',len(names),'SHA256',sha256(out.read_bytes()).hexdigest())
