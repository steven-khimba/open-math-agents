from ast import literal_eval
from quartic_rows import prime
from collections import Counter
import sys
def readrows(path='adjacent.log',key='left '):
    return [literal_eval(l[len(key):]) for l in open(path) if l.startswith(key)]
def images(row,q):
    H,A,B,C,t,(U,V,F,G),D=row
    assert q not in H and q>2
    sq={x*x%q for x in range(q)}
    for i in range(q+1):
        u,w=(i,1) if i<q else (1,0)
        if (u*u+w*w)*A%q not in sq:continue
        L=[u*U%q,w*V%q,(u+w)*F%q,(u-w)*G%q]
        if len({x in sq for x in L if x})==1:yield u,w
def first(row):
    for q in range(3,263,2):
        if q in row[0] or not prime(q):continue
        if not list(images(row,q)):return q
if __name__=='__main__':
    rows=readrows()
    keep=[]
    for row in rows:
        q=first(row)
        if q:print('empty',q,row)
        else:keep.append(row)
    for row in keep:print('left',row)
    print(len(keep),len(set(r[0] for r in keep)))
