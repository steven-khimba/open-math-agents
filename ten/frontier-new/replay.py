"""Audit all compatible phases of the original defect-cycle controls."""
import sys
from pathlib import Path
from math import isqrt
from collections import Counter
branches=Counter()
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'experiments'))
from h2_defect_cycles import cycles,v2
count=valid=offsets=0
for M in (1,3,7,15,31,63,127):
 for R in range(1,501,2):
  for C in cycles(R,M):
   count+=1
   T=sum(v2(R+d) for d in C)
   phases=[s for s in range(1,T+1) if (2**s+C[0])%R==0]
   valid+=bool(phases)
   for s in phases:
    offsets+=1
    assert (2**T-1)%R==0
    candidates=[]
    for f in C:
     r=R.bit_length()+(s-R.bit_length())%T
     assert (2**r+f)%R==0
     candidates.append((r,f))
     s-=v2(R+f)
    r,f=min(candidates)
    Y=(2**r+f)//R
    h,g=min((1+(r0-1)%T,f0) for r0,f0 in candidates)
    assert (R+g)%2**h==0 and R<=M+2 and max(C)<=R and Y<=2*R+1
    assert 1<Y<=R+2*M and 2**r<=R*(R+M)
    if R>1:
     t=v2(R+f)
     u=r-t
     d=(R+f)>>t
     assert u>=1 and (1<<u)+d==R and Y==2**t-1
     q=next((v for v in range(2,isqrt(Y)+1) if Y%v==0),Y)
     if q!=Y:
      branches['composite']+=1
      assert q*q<=2*R+1
     elif R%q:
      branches['coprime prime']+=1
      assert (pow(2,r+t*T,R*q)+f)%(R*q)==0
     else:
      branches['shared prime']+=1
      assert t<=2 or Y**2<=3*R
     assert any((pow(2,r+j*T,R*q)+f)%(R*q)==0 for j in range(1,min(t,q)+1 if R%q else q+1))
    # First return of the affine permutation on residues mod Y
    a=pow(2,T,Y)
    b=((2**T-1)//R*f)%Y
    x=0
    for period in range(1,Y+1):
     x=(a*x-b)%Y
     if not x: break
    assert x==0
    for k in (1,17,1000000007):
     j=(-k)%period
     assert (pow(2,r+T*(k+j),R*Y)+f)%(R*Y)==0
print(count,'cycles',valid,'compatible',offsets,'phases checked')
print(branches)
