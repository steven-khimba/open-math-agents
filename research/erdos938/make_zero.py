"""Generate untrusted hints for the kernel-checked example with no square."""
from pathlib import Path
from math import isqrt
from rays import icbrt
p=Path(__file__).with_name('ZeroSquares.lean')
s=p.read_text()
a=15344450649475200
def tree(l,r):
    if r-l<=32:
        xs=', '.join(f'({isqrt(a//i**3)},{icbrt(a//i**2)})' for i in range(l,r))
        return f'(cert {l} {r} [{xs}] (by decide +kernel) (by decide +kernel))'
    m=(l+r)//2
    return f'(join\n {tree(l,m)}\n {tree(m,r)})'
begin='-- BEGIN GENERATED\n'
end='-- END GENERATED'
p.write_text(s.split(begin)[0]+begin+'theorem full : Rows 1 1727 :=\n '+tree(1,1727)+'\n'+end+s.split(end)[1])
