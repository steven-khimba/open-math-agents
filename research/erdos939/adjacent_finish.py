from adjacent_orientation import choices, oriented
from adjacent_mw import *
from math import prod
import subprocess
rows=readrows('adjacent_local.log')
assert len(rows)==16
def gp(code):
    p=subprocess.run(['gp','-fq'],input=code+'\n',text=True,capture_output=True,check=True)
    assert not p.stderr,p.stderr
    return p.stdout.strip()
for j in (4,12):
    H,A,B,C,t,(U,V,F1,G),D=rows[j]
    d=2*F1*G*A
    assert gp(f'E=ellinit([{d}^2,0]);print([ellrank(E)[2],elltors(E)[1]])')=='[0, 2]'
    print(j,'rank zero',d)
assert list(choices(rows[9]))==[(35,96)] and not list(oriented(rows[9],13,(35,96)))
print(9,'Gaussian obstruction at 13')
row=rows[6]
assert row[1]==185 and row[-1][2]==10730
assert gp('d=10730;E=ellinit([0,-2*d,0,2*d^2,0]);P=[23680/9,18618400/27];print([ellrank(E)[2],elltors(E)[1],ellisoncurve(E,P),lift(Mod(ellmul(E,P,2),5)),ellcard(E,11)])')=='[1, 2, 1, [1, 1], 10]'
assert list(images(row,11))==[(2,1)] and targets(row,2,11,10730)=={(4,4),(4,7)}
print(6,'incompatible at 5 and 11')
data=dict(parse(l) for l in open('adjacent_gen.log'))
done={4,6,9,12}
for line in open('adjacent_mw.log'):
    if line.startswith('empty'):q=int(line.split()[1])
    if not line.startswith('excluded'):continue
    j,i=map(int,line.split()[1:])
    row=rows[j];d=row[-1][i];G=data[d]
    N=len(points(q,d))
    M=prod(l**e for l,e in [(2,5),(3,2),(5,1),(7,1),(11,1),(13,1)] if N%l==0 and sat(d,G,l))
    f=N//gcd(N,M)
    # GP checks the subgroup and all target images using its own group law.
    def vec(P):return '[0]' if P is None else '['+','.join(map(str,P))+']'
    gens=','.join(vec(reduction(g,q)) for g in G+[(F(0),F(0))])
    S=','.join(vec(P) for P in targets(row,i,q,d))
    code=f'''d={d};E=ellinit([0,-2*d,0,2*d^2,0]);print([ellrank(E)[2],elltors(E)[1],ellcard(E,{q})])
E=ellinit([0,-2*d,0,2*d^2,0],{q});L=Set([[0]]);g=[{gens}];s=[{S}];f={f};
for(i=1,#g,T=ellmul(E,g[i],f);W=L;for(k=1,ellorder(E,T),W=Set(apply(x->lift(elladd(E,x,T)),W));L=setunion(L,W)))
print(#setintersect(L,Set(apply(x->lift(ellmul(E,x,f)),s))))'''
    out=gp(code)
    assert out==f'[{len(G)}, 2, {N}]\n0',(j,out)
    print(j,'GP subgroup disjoint',d,q,f)
    done.add(j)
assert done==set(range(16))
print('all 16 placements excluded')
