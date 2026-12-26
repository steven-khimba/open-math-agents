from sympy import factorint, n_order, integer_nthroot
for n in (6,60,90,87360,146361946186458562560000):
    blocks={int(p**e):int(p) for p,e in factorint(n).items() if p!=2}
    for x in blocks:
        if (x+1)//2 in blocks:
            continue
        y,h=x,0
        while 2*y-1 in blocks:
            y,h=2*y-1,h+1
        assert (2**h)*(x+1)-y==2**(h+1)-1
        for q in factorint(x+1):
            if q!=2:
                assert h<=n_order(2,q)-1
    print(n,'passed')
hits=[]
for t in range(2,257):
    for h in range(t):
        y=2**(t+h)-2**(h+1)+1
        p,square=integer_nthroot(y,2)
        if square:
            assert p!=2**t-1
            if h>=2:
                sign=1 if p%4==1 else -1
                d=(p-sign)//2**h
                assert p==2**h*d+sign and d>=2**(h-1)-1
                assert 2**t==2**h*d*d+2*(sign*d+1)
            hits.append((t,h,int(p)))
print('square candidates',hits)
