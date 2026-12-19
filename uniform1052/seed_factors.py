from square import factors,prime
from chain import gap,Counter,F
known={
5:[641],6:[274177,67280421310721],7:[59649589127497217],8:[1238926361552897],9:[2424833],
10:[45592577,6487031809],11:[319489,974849,167988556341760475137,3560841906445833920513],
12:[114689,26017793,63766529,190274191361,1256132134125569],
13:[2710954639361,2663848877152141313,3603109844542291969],
15:[1214251009,2327042503868417],16:[825753601],18:[13631489]}
def check(s):
    D=known[s]
    for p in D:assert prime(p) and pow(2,1<<s,p)==p-1
    choices=[p for p in D if p%3==2]
    if len(choices)>1:return 'multiple'
    if choices:
        q,=choices
        if q<524289 or q>=2**78:return 'range'
        c=q.bit_length()
        stats=Counter()
        if not gap(q,(F(2**c,q),{q},0,c),stats,20):return 'gap',q,stats
    stack=[p for p in D if p not in choices]
    seen=set()
    while stack:
        p=stack.pop()
        if p in seen:return 'duplicate',p
        seen.add(p)
        if p%3==2 and p!=5:return 'mod3',p
        for b,e in factors(p+1).items():
            if b!=2:
                if e>1:return 'multiple copies',b
                stack.append(b)
    return 'open',choices
if __name__=='__main__':
    for s in known:print(s,check(s),flush=True)
