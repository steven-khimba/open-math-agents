"""Test exponents inside the two respective enlarged ranges."""
from lattice_check import sample
for p,r in [(4,15),(3,10)]:
    for X in (10**5,10**6,3*10**6):
        targets,clean,exact=sample(X,p,r)
        print(f'X={X} alpha={p}/{r} targets={targets} clean={clean} exact={exact}')
