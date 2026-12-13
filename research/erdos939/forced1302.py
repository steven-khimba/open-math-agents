import variable_cusp as V
from link_primes import good,prod
from full import mul,rotations
from joint import allimages,project
for t,p,I in [((2,-1,593),593,[1,2]),((2,-3,211),211,[0,1,2])]:
    cards=dict(good(t,p,25000))
    def images(t,q):
        if q not in cards:yield from allimages(t,q);return
        N=cards[q]
        for v in allimages(t,q):
            if all(mul(N[i]//p,project(rotations(t)[i],rotations(v)[i],q),q,prod(t)*t[(i+2)%3]) is None for i in I if N[i]%p==0):yield v
    V.allimages=images
    V.qs=[q for q in range(3,110) if all(q%j for j in range(2,int(q**0.5)+1))]+list(cards)
    print(t,V.solve(t,limit=25000,bound={2:4,3:1,5:1,7:1}))
