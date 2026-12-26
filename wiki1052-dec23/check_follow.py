"""Integer certificate for the three-state growth inequality. Requires NumPy."""
import numpy as np
from fractions import Fraction as F
N=256
unit=10**6
rho=81000
# log 2 upper bound by atanh(1/3).
def series(z):
    return sum(2*z**(2*i+1)/(2*i+1) for i in range(10))
v=F(1,3)
upper=series(v)+2*v**21/(21*(1-v*v))
assert upper<F(693148,1000000)
def price(i):
    x=F(i,2*N)
    return int(unit*sum(x**j/j for j in range(1,11))/upper)
# Labels A,F,B in that order. The last bin includes everything above 1.
i=np.arange(N,dtype=np.int64)
p=i[:,None]+1
q=i[None,:]+1
a=2*N-p
b=2*N-q
H=100000
def need(l,r):
    # Find first allowed third bin by the inequalities at all upper endpoints.
    if 2 in (l,r): return np.zeros((N,N),dtype=np.int64)
    def rule(t,x,y):
        gap=t*(H-1)*N**3-H*(x*p*N**2+y*a*q*N)
        return np.maximum(0,(gap-1)//(H*a*b))
    if l==1: return rule(1,1,1+(r==1))
    if r==1: return rule(1,2,3)
    return np.where(H*(2*p*N+2*a*q)>=(H-1)*N**2,0,rule(2,3,2))
w=np.array([[need(l,r) for r in range(3)] for l in range(3)])
assert 0<=w.min()<=w.max()<N
# Products and differences above are < 20*H*N**3 in absolute value.
assert 20*H*N**3<2**62
# B at p gets a reduced price if p>=1/8 or if next step can have k=0.
bad=np.where(8*p>=N,0,np.maximum(0,((H-1)*N-3*H*q-1)//(2*H)))
cost=np.array([price(int(j)) for j in i])[None,:,None]+np.array([-rho,-rho,rho])[:,None,None]
V=np.zeros((3,N,N),dtype=np.int64)
for step in range(100):
    tail=np.minimum.accumulate(V[:,:,::-1],axis=2)[:,:,::-1]
    result=cost+tail[np.arange(3)[None,:,None,None],i[None,None,None,:],w].min(axis=1)
    result[2]=np.minimum(result[2],cost[2]+tail[0,i[None,:],bad]-44000)
    result[2]=np.minimum(result[2],cost[2]+tail[:,i[None,:],0].min(axis=0)-44000+np.where(8*p>=N,0,unit))
    if np.all(V<=result): break
    V=np.minimum(V,result)
    assert V.min()>-unit
else: raise AssertionError
print('states',V.size,'updates',step,'min',V.min(),'max',V.max(),'least slack',(result-V).min())
# For z<=c or z>=c with next k=1 or >=2.
c=F(43,20)
for ratio in (3/c,36/(3+c)**2,9/(3+2*c)):
    assert ratio**10>8
delta=series(F(1,7))/upper
gamma=F(3,20)
assert (2*rho-44000)*(delta+gamma)<=2*rho*delta
alpha=F(rho,unit-rho)
beta=(delta+gamma)/2
k=alpha*beta/(2*(alpha+beta))
print('coefficient ceilings',float(1/(4*(1+k))),float(1/(1+2*k)))
assert 1/(4*(1+k)) < F(241876,10**6)
assert 1/(1+2*k) < F(937049,10**6)
