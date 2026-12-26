"""Edge-list replay. Delete edges without predecessors or successors in parallel."""
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

# Number of consecutive 5s after the previous step, destination and label.
edges=np.array([(0,0,1),(1,0,1),(2,0,1),(0,1,5),(1,2,5)],dtype=np.int64)
lost=0
for p,cap in zip((7,11,13,17,19,23,29,31,37),(2,4,7,10,20,37,21,19,90)):
    a,b,t=edges.T
    z=np.arange(1,p)[:,None]
    y=((z<<t)-1)%p
    i,j=np.nonzero(y)
    # Residue-major numbering differs from the C++ program.
    n=int(max(max(a),max(b)))+1
    a,b,t=a[j]+i*n,b[j]+(y[i,j]-1)*n,t[j]
    rounds=0
    while rounds<cap:
        keep=(np.bincount(b,minlength=n*(p-1))[a]>0)&(np.bincount(a,minlength=n*(p-1))[b]>0)
        if keep.all():
            break
        a,b,t=a[keep],b[keep],t[keep]
        rounds+=1
    lost+=2*rounds
    live,ix=np.unique(np.concatenate([a,b]),return_inverse=True)
    edges=np.column_stack((*ix.reshape(2,-1),t))
    print("prime",p,"states",len(live),"rounds",rounds,"fives",int((t==5).sum()),"total loss",lost)
assert not (t==5).any() and lost<=420
assert 420+59<480 and 480+30<=512
