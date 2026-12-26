"""Exact certificate for the growth bound. Uses NumPy and rational series."""
import numpy as np
from fractions import Fraction as F
N=128
reps=55
unit=10**6
# log 2 upper bound by atanh(1/3).
def series(z):
    return sum(2*z**(2*i+1)/(2*i+1) for i in range(10))
v=F(1,3)
upper=series(v)+2*v**21/(21*(1-v*v))
assert upper<F(693148,1000000)
def price(i):
    x=F(i,2*N)
    return int(unit*sum(x**j/j for j in range(1,11))/upper)
# Labels A,F,B,Z in that order. The last bin includes everything above 1.
i=np.arange(N,dtype=np.int64)
p=i[:,None]+1
q=i[None,:]+1
a=2*N-p
b=2*N-q
H=100000
def need(l,r):
    # A,F,B,Z
    def rule(t,x,y):
        gap=t*(H-1)*N**3-H*(x*p*N**2+y*a*q*N)
        return np.maximum(0,(gap-1)//(H*a*b))
    if 2 in (l,r): return np.zeros((N,N),dtype=np.int64)
    A=np.where(H*(2*p*N+2*a*q)>=(H-1)*N**2,0,rule(2,3,2))
    if l==1: return rule(1,1,1+(r==1))
    if r==1: return rule(1,2,3)
    return A
w=np.array([[need(l,r) for r in range(4)] for l in range(4)])
assert 0<=w.min()<=w.max()<N
price=np.array([price(int(j)) for j in i],dtype=np.int64)
# Only F and Z allow fresh log weight at most 10^-7 b.
M=N
labels=np.arange(4)
g=np.arange(M)[:,None]
ind=[]
for l in labels:
    if l in (1,3):
        gx=np.maximum(0,((g*N+M*(N-p.T))*10**7-M*N)//((2*N-p.T)*10**7))
    elif l==2: gx=g//2+0*p.T
    else: gx=np.maximum(0,(g*N-M*p.T)//(2*N-p.T))
    gx[:,-1]=0  # Last p bin permits p>=1.

    ind.append(gx)
G=np.arange(M,dtype=np.int64)[:,None,None]
def certify(rho,pen,bonus,divisor=4):
    cost=price[None,:,None]+np.array([0,0,pen,-pen])[:,None,None]-rho
    V=np.zeros((4,M,N,N),dtype=np.int64)
    cost=np.broadcast_to(cost[:,None,:,:],V.shape).copy().astype(np.int64)
    for l in labels:
        if l in (0,3):
            cost[l]+=np.where(p*divisor<N,bonus,0)
        if l!=2:
            u=M if l==3 else G
            cost[l]+=np.where(H*M*((1+(l!=0))*p*N+a*q)>=(H*u-M)*N**2,0,20*unit).astype('int64')
    cost[3]+=np.where(H*M*(p*N+a*q)>=(H*G-M)*N**2,0,20*unit).astype("int64")

    # For each allowed pair take the suffix minimum in the third bin.
    for step in range(reps):
        tail=np.minimum.accumulate(V[:,:,:,::-1],axis=3)[:,:,:,::-1]
        result=np.empty_like(V)
        for l in labels:
            z=np.full_like(V[0],100*unit)
            for t in labels:
                shape=tail[t,:,i[None,:],w[l,t]].transpose(2,0,1)
                np.minimum(z,shape[ind[l][:,:,None],i[None,:,None],i[None,None,:]],out=z)
            result[l]=cost[l]+z
        assert np.min(V)>=-unit and np.max(V)<=0
        if np.all(V<=result): break
        V=np.minimum(V,result)
    else: raise AssertionError('no potential')
    assert (V[:,1:]>=V[:,:-1]).all()
    assert 100*H*N**3 < 2**62 and rho > 0
    print("states",V.size,"updates",step,"min",V.min(),"max",V.max(),"slack",(result-V).min())
    print('fraction',F(1,divisor),'loss',F(rho,unit),'weight',F(pen,unit),'low fraction allowance',F(bonus,unit),flush=True)

certify(80000,160000,0)
certify(105000,145000,100000)
certify(96000,132000,98000,5)
