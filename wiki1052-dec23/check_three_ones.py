"""No long cycle of steps 1,5 avoiding 111. Python 3, NumPy and SciPy."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")

# Rows are (source, destination, step). State is the current trailing count of 1s.
edges=np.array([(0,1,1),(1,2,1),(0,0,5),(1,0,5),(2,0,5)],dtype=np.int32)
n=3
primes=[7,31,11,13,17,19,23]
for p in primes:
    # Each old state is lifted to p-1 states. Retain every nonzero residue.
    x=np.arange(1,p,dtype=np.int32)[:,None]
    y=((x<<edges[:,2])-1)%p
    i,j=np.nonzero(y)
    a=edges[j,0]+i.astype(np.int32)*n
    b=edges[j,1]+(y[i,j]-1)*n
    t=edges[j,2]
    n*=p-1
    assert min(a.min(),b.min())>=0 and max(a.max(),b.max())<n
    g=csr_matrix((np.ones(len(a),dtype=np.int8),(a,b)),shape=(n,n))
    _,c=connected_components(g,directed=True,connection='strong')
    ok=c[a]==c[b]
    # Every closed walk uses only these edges, including any self-loops.
    live,ix=np.unique(np.concatenate([a[ok],b[ok]]),return_inverse=True)
    print(p,"states",n,"edges",len(a),"cyclic states",len(live),"cyclic edges",sum(map(int,ok)))
    edges=np.column_stack((*ix.reshape(2,-1),t[ok])).astype(np.int32)
    n=len(live)
assert not n
print("unpruned state bound",3*prod(p-1 for p in primes))
