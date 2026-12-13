from linked_lines import *
for t,p,I in [((2,-593,1),593,[0,1,2]),((2,-1,593),593,[1,2]),((2,-3,211),211,[0,1,2])]:
    for q,N in good(t,p,120000):
        J=[i for i in I if N[i]%p==0]
        if not J or q%4==3:continue
        if not any(all(mul(N[i]//p,project(rotations(t)[i],rotations(v)[i],q),q,prod(t)*t[(i+2)%3]) is None for i in J) for v in allimages(t,q)):
            print(t,q,N,J);break
    else:print(t,'left')
