from pathlib import Path
src=Path('small33.py').read_text()
src=src.replace('U=int(sys.argv[1])','U=budget')
src=src.replace('stats[0]+=1','if n0%n:return\n    stats[0]+=1')
src=src.replace('print("solution",n)','found.append(n)')
src=src.replace('print(\'stats\',stats)','assert n0 in found,found')
from sympy import factorint,isprime
for n0 in (6,60,90,87360,146361946186458562560000):
    odd={p**e for p,e in factorint(n0).items() if p!=2}
    budget=sum((x+1)//2 not in odd and not isprime((x+1)//2) for x in odd)
    exec(src,dict(n0=n0,budget=budget,found=[]))
    print(n0,budget,'passed')
