"""Check the core identity and the precise strictness needed for separation."""
from sympy import symbols, cancel
A,m,b,S,F,Q,W,T,U=symbols('A m b S F Q W T U')
delta=F/Q-b*S/(A*m)
C=U*b*S/(A*m)-W*F/Q
assert cancel(T*F/Q-C-U*delta-(T+W-U)*F/Q)==0
print('Full core identity passed')
for t in range(1,33):
    for p in range(t+1):
        for f in range(t,2*t+1):
            assert (t-p-f<0)==(p>0 or f>t)
    for q in range(1,t+1):
        assert t-q-t<0
    for e in range(1,t+1):
        for v in range(1,e):
            for l in range(e-v):
                assert -e < -l-v < -l
print('Strict errors, equality boundary and separation margins passed')
