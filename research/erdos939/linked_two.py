from linked import *
def depth(P):
    x=P[0].denominator
    return ((x&-x).bit_length()-1)//2
def constrain(t,data):
    eq=[]
    for i,(a,b,c) in enumerate(rotations(t)):
        d=a*b*c*c
        if d not in data:continue
        G,orders,gens=data[d]
        if orders!=[2] or not required_odd((a,b,c)):continue
        B=plus(G,G,d)
        v=depth(B)
        if v<2:
            V=B
            for _ in range(4):
                if depth(V):break
                V=plus(V,V,d)
            if depth(V):return 'shallow',i,v
            continue
        if not character(G,d) and not sat(G,d,2):continue
        if i==1 and v%2:return 'odd',i,v
        eq.append((v//2 if i==1 else v-1,i))
    if len(set(j for j,i in eq))>1:return 'conflict',eq
    if eq:return 'fixed',eq[0][0]
def check():
    from collections import Counter
    L=[ast.literal_eval(l.split(' ',1)[1]) for l in open('excess.log') if l[0].isdigit() and 801<=int(l.split()[0])<=1302]
    data=getdata({a*b*c*c for t in L for a,b,c in rotations(t)})
    C=Counter()
    for t in L:
        res=constrain(t,data)
        C[res[0] if res else 'unknown']+=1
        if res:print(t,res)
    print(C)
if __name__=='__main__':check()
