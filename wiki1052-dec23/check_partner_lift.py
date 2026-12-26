"""Simultaneous lifting of b and -1/b for the ternary prime layer."""
N=4096
M=1<<(N+32)
b=3
power=27
step=pow(3,8,M)
peak=0
worst=None
for t in range(3,N+24):
    assert (power+5)%(1<<(t+2))==0
    assert 0<b<1<<t
    if b>=1<<N:break
    m=1<<(t-1)
    j=(-pow(b,-1,m))%m
    assert j>0 and (j*b+1)%m==0
    if m//j>peak:
        peak=m//j
        worst=t
    if (power+5)%(1<<(t+3)):
        b+=1<<t
        power=power*step%M
    step=step*step%M
assert b>=1<<N and power==pow(3,b,M)
print('All b below 2^%d covered through t=%d'%(N,t-1))
print('Maximum floor(2^(t-1)/j)',peak,'at t',worst)
