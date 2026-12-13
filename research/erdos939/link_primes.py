import subprocess
from math import isqrt,prod
def good(t,p,limit):
    ds=[prod(t)*t[(i+2)%3] for i in range(3)]
    code=f"""D={ds};E=vector(3,i,ellinit([D[i],0]));
forprime(q=3,{limit},if({prod(t)}%q && (q%4==1 || (q+1)%{p}==0),V=vector(3,i,ellcard(E[i],q));if(prod(i=1,3,V[i])%{p}==0,print(q," ",V))))
"""
    import ast
    pr=subprocess.run(['gp','-fq'],input=code,text=True,capture_output=True,check=True)
    assert not pr.stderr,pr.stderr
    return [(int(s.split()[0]),ast.literal_eval(s.split(' ',1)[1])) for s in pr.stdout.splitlines()]
if __name__=='__main__':
    for t,p in [((2,-431,-1),431),((1,-881,1),881),((8,-1,113),113)]:
        print(t,good(t,p,45000)[:12])
