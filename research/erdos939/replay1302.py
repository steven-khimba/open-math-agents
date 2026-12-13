from coverage1302 import logged
from residual1302 import L
from math import prod
from subprocess import check_output
remaining={t for f in ('interval1302.log','resume1302.log') for (_,t),r in logged(f) if r=='None'}
assert len(remaining)==16
for t,p,I,limit in [
 ((2,-431,-1),431,(0,1,2),5200),((1,-881,1),881,(0,1),51500),
 ((8,-1,113),113,(0,1),14800),((1,-41,-23),41,(0,2),2200),
 ((2,-43,11),43,(0,1,2),1100),((8,-127,-1),127,(0,1,2),2600),
 ((41,-31,-1),41,(1,2),12000),((2,-11,59),59,(0,1,2),12000),
 ((1,-1297,1),1297,(0,1),24000)]:
    assert L.solve(t,p,limit,I),t
    print('excluded',t)
    remaining.remove(t)
for t,p,I,limit in [((2,-593,1),593,(0,1,2),11000),((2,-1,593),593,(1,2),16700),((2,-3,211),211,(0,1,2),4300)]:
    assert L.solve(t,p,limit,I,zero=True)
    print('forced zero',t,I)
def check(cmd,strings):
    s=check_output(['python3']+cmd.split(),text=True)
    print(s)
    assert all(x in s for x in strings)
check('triple1045.py',['excluded True'])
remaining.remove((11,-95,-1))
check('check1103.py',['excluded True'])
remaining.remove((1,-1103,-1))
check('central.py 1201 1217',['d 1201 ','d 1217 '])
for p in (1201,1217):remaining.remove((1,-1,p))
check('forced1302.py',['(2, -1, 593) True','(2, -3, 211) True'])
remaining.remove((2,-1,593));remaining.remove((2,-3,211))
assert remaining=={(2,-593,1)}
t=remaining.pop();q=4621
N=dict(L.good(t,593,q))[q][1]
assert N==4744 and not any(L.mul(N//593,L.project(L.rotations(t)[1],L.rotations(v)[1],q),q,prod(t)*t[0]) is None for v in L.allimages(t,q))
print('all 16 residuals excluded')
