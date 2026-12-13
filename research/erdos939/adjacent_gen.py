from adjacent_local import *
import subprocess
rows=readrows('adjacent_local.log')
ds=sorted(set(d for r in rows for d in r[-1]))
code='default(parisizemax,256000000);\n'
for d in ds:code+=f'd={d};E=ellinit([0,-2*d,0,2*d^2,0]);r=ellrank(E);print(d,"|",r[2],"|",r[4],"|",elltors(E)[1])\n'
subprocess.run(['gp','-fq'],input=code,text=True,check=True)
