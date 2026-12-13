"""Recompute the successful chains with GP finite groups."""
from linked_two import *
def split(line):
    i=line.index(')')+1
    return ast.literal_eval(line[:i]),ast.literal_eval(line[i:])
def replay():
    cases=dict(split(line) for line in open('linked.log') if line.startswith('('))
    depths=dict(split(line) for line in open('linked_two.log') if line.startswith('(') and 'fixed' not in line)
    assert len(cases)==12 and len(depths)==4 and depths.keys()<=cases.keys()
    data=getdata({a*b*c*c for t in cases for a,b,c in rotations(t)})
    gp=['''default(parisizemax,256000000);
satcheck(d,g,l,p)={my(C=ellinit([d,0],p),T=[0,0],V=Set([[0]]),G=if(denominator(g[1])%p,lift(Mod(g,p)),[0]));for(x=0,p-1,for(y=0,p-1,if(ellisoncurve(C,[x,y]),V=setunion(V,Set([lift(ellmul(C,[x,y],l))])))));print(isprime(l)&&isprime(p)&&d%p&&!setsearch(V,G)&&!setsearch(V,lift(elladd(C,G,T))))};
ordcheck(d,g,q)={my(C=ellinit([d,0],q),B=ellmul(ellinit([d,0]),g,2));print([if(denominator(B[1])%q,ellorder(C,B),1),ellcard(C)])};
''']
    expected=[]
    def test(code,want):
        gp.append(code)
        expected.append(want)
    for t,(j,steps) in cases.items():
        assert prod(t)!=0 and all(gcd(t[k],t[k-1])==1 for k in range(3))
        M={};params={};parity={};vals={}
        for i in steps[0][-1]:
            a,b,c=rotations(t)[i];d=a*b*c*c
            G,orders,gens=data[d];assert orders==[2]
            s=f'[{G[0]},{G[1]}]'
            params[i]=d,s
            v=depth(plus(G,G,d))
            test(f'd={d};E=ellinit([d,0]);G={s};B=ellmul(E,G,2);print([ellisoncurve(E,G),ellrank(E)[2],elltors(E)[1],valuation(denominator(B[1]),2),!issquare({-a*c})&&!issquare({-b*c})])',[1,1,2,2*v,int(required_odd((a,b,c)))])
            parity[i]=required_odd((a,b,c))
            K=seeds(plus(G,G,d),d)
            M[i]=K
            for p,e in primepowers(K):
                assert e==1 and p>2 and d%p==0
                test(f'Z=ellmul(E,G,4);print(isprime({p})&&denominator(Z[1])%{p}&&numerator(Z[2])%{p})',1)
            if parity[i] and t in depths:
                vals[i]=v
                test(f'print(valuation(denominator(ellmul(E,B,16)[1]),2)>0)',1)
                test(f'satcheck(d,G,2,{sat(G,d,2)})',1)
        if t in depths:
            targets=[v//2 if i==1 else v-1 for i,v in vals.items()]
            assert min(vals.values())<2 or len(set(targets))>1
        for num,(i,q,K,cert,orders) in enumerate(steps):
            assert M[i]==K and q>2 and prod(t)%q and orders.keys()==M.keys()
            test(f'print(isprime({q}))',1)
            for k,(r,N) in orders.items():
                d,s=params[k]
                test(f'ordcheck({d},{s},{q})',[r,N])
            r,N=orders[i];assert K%r==0
            rem=N//gcd(N,2*K)
            d,s=params[i]
            for l,p in cert.items():
                test(f'satcheck({d},{s},{l},{p})',1)
                while rem%l==0:rem//=l
            assert rem==1
            if num+1==len(steps):assert parity[j] and orders[j][0]%2==0
            for k,(r,N) in orders.items():M[k]=lcm(M[k],r)
    p=subprocess.run(['gp','-fq'],input='\n'.join(gp)+'\n',text=True,capture_output=True,check=True)
    assert not p.stderr.replace('  ***   Warning: new maximum stack size = 256000000 (244.141 Mbytes).','').strip(),p.stderr[:500]
    got=[ast.literal_eval(s) for s in p.stdout.splitlines()]
    assert len(got)==len(expected)
    for i,(a,b) in enumerate(zip(got,expected)):assert a==b,(i,gp[i+1],a,b)
    print('GP checks',len(got),'chains',len(cases),'extra 2-adic contradictions',len(depths))
if __name__=='__main__':replay()
