"""Cross-check mass in collision-free, exact-once factors against radical loss."""
from sympy import factorint
from math import prod
for a in range(1,151):
    seed=2**a+1
    f=factorint(seed)
    C=prod(p**e for p,e in f.items() if not a%p)
    U=prod(p for p,e in f.items() if a%p and e==1)
    rad=prod(f)
    assert seed%U==0 and (seed//U)<=C*(seed//rad)**2
    assert (seed//U)<=a*(seed//rad)**2
    if a in [9,18,27,45,63,105,135,150]:print(a,C,U,seed//U)
print('checked 1..150')
