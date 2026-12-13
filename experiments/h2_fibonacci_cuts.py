"""Integer checks for the modular and successive-cut estimates."""
from sympy import factorint


def modular(t,D,S,H,d):
    x = (D<<t)-1
    assert d > 0 and (d+(H<<S))%x == 0
    assert 8*H*D**(S//t+1)*d >= x


for t in range(1,21):
    for D in range(1,16,2):
        x = (D<<t)-1
        for S in range(t,5*t+1):
            for H in range(1,32,2):
                modular(t,D,S,H,(-(H<<S)-1)%x+1)


def check(n):
    rows = sorted(int(p**e) for p,e in factorint(n).items())
    binary = n & -n
    k = sum(x != binary and bool(x & (x+1)) for x in rows)
    U,V,S = 1,2,0
    previous = None
    for y in rows:
        H = U>>S
        P = U*H*32*(k+3)
        assert 0 < (V-U)*(y+1) <= V*(k+3)
        assert y+1 <= P
        if previous is not None:
            assert y+1 <= previous
        if y == binary:
            return
        t = ((y+1)&-(y+1)).bit_length()-1
        D = (y+1)>>t
        previous = P if D == 1 else None
        U,V,S = U*(y+1),V*y,S+t
        modular(t,D,S,U>>S,V-U)
    raise AssertionError


for n in (6,60,90,87360,146361946186458562560000):
    check(n)
    print(n)
