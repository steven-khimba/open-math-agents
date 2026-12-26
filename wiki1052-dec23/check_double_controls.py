"""Reconcile the search logs and test the boundary arithmetic."""
from pathlib import Path

if not __debug__: raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
def read(name):return (root/name).read_text().splitlines()
a=read('check_double_escape.log')
assert a==read('replay_double_escape.log') and len(a)==1543
rows=[tuple(map(int,t.split())) for t in a]
assert sum(t for _,_,t in rows)==1480322604
for code,last,total in [(4,109,122565854),(8,120,1314597103),(16,85,9209501),
                        (32,93,3130463),(64,156,3882848),(128,286,6907274),
                        (256,541,12186744),(257,533,7842817)]:
    b=min(code,256)
    data=[(n,t) for bb,n,t in rows if bb==code]
    assert [n for n,_ in data]==list(range(b.bit_length()+1 if b<256 else 225,max(122,2*b+32)+1))
    assert max(n for n,t in data if t)==last and sum(t for n,t in data)==total
assert (257,450,7122) in rows
for name in ['check','replay']:
    assert [int(r.split()[-1]) for r in read(name+'_double_escape_types.log')]==[6046,171,147,758,0]
print("A: 1543 levels, 1480322604 tuples, 7122 checked at precision 450")
data=read('replay_single_jump.log')
assert data==read('single_jump.log')[:320]
c=dict(tuple(map(int,t.split())) for t in data)
assert list(c)==list(range(320)) and c[225]==873 and c[319]==11 and sum(c.values())==143638
print("B: 320 levels, 143638 tuples, 873 at relative length 225, 11 final shapes")
# Test repeated insertion into every surviving form, using the original product.
import ast
def integer(shape):
    v=0
    j=0
    for i,t in enumerate(shape):
        if i%2==0:v+=((1<<t)-1)<<j
        j+=t
    assert j==319
    return v
tested=0
for ln in read('single_jump.log')[321:]:
    assert ln.startswith('runs ') and ln.endswith(' 1')
    shape=ast.literal_eval(ln[5:-2])
    for b in [256,260,264,512,1024,2048,4096]:
        d=b-31
        modulus=1<<(2*d+94)
        product=1+(1<<b)
        for t in shape:
            w=integer(t)
            c=1+w
            low=(1<<31) if t[0]==31 else 0
            c=low+((c-low)<<(b-256))
            v=(c<<d)-1
            if low:
                assert v%(1<<(2*b+29))==((1<<b)-1)+(((1<<29)-1)<<(2*b))
            product=product*v%modulus
        assert product==1
        if b&(b-1)==0:assert pow(2,b,11)!=1
        tested+=1
assert tested==77
print(tested,"insertions verified against the full integer product and the run lengths")
for length in range(322,600):
    for distance in (1,2,7,9,119,330):
        for u in range(9,(length-8)//2+2):
            # j=N+8-distance, H=N+length
            if 2*u<length-8:
                v=length-8+distance-u
                assert 2*v>length-8 and 2*(u-distance)<length-8
print("Boundary step inequalities checked for all offsets 322 through 599 at six starting distances")
