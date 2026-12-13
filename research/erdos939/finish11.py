from extra import *
import re
def run(rows):
    ds={a*b*c*c for t in rows for a,b,c in rotations(t)}
    code=''.join(f'E=ellinit([0,0,0,{d},0]);r=ellrank(E);if(r[1]==2 && r[2]==2,print({d},"|",r[4],"|",elltors(E)))\n' for d in sorted(ds))
    proc=subprocess.run(['gp','-fq'],input=code,capture_output=True,text=True,check=True)
    two.cases=set(rows)
    two.raw={}
    for l in proc.stdout.splitlines():
        D,L,T=l.split('|')
        G=[tuple(Fraction(x.strip()) for x in s.split(',')) for s in re.findall(r'\[([^\[\]]+)\]',L)]
        order,orders,gens=ast.literal_eval(T)
        if len(G)!=2 or not all(o==2 for o in orders):continue
        two.raw[int(D)]=G,gens
    db=getdata(ds)
    reports={t:solve(t,db) for t in rows}
    for t,v in reports.items():print('rank two',t,v,flush=True)
    return [t for t,v in reports.items() if not v]
if __name__=='__main__':run([ast.literal_eval(l[7:-7]) for l in open('extra11sieve.log') if 'False' in l])
