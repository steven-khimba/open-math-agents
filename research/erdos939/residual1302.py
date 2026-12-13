import linked_lines as L
from fractions import Fraction as F
import subprocess,re
original=L.generators
def extra(d):
    if d==-38663:
        G=(F(-23575,784),F(23391115,21952))
    elif d==-1103:
        pts={int(l.split('|')[0]):tuple(F(x.strip()) for x in l.split('|')[1].strip()[1:-1].split(',')) for l in open('heegner1103.log')}
        if d not in pts:return original(d)
        G=pts[d]
    else:return original(d)
    x,y=G
    assert y*y==x**3+d*x and y
    out=subprocess.check_output(['gp','-fq'],input=f'E=ellinit([{d},0]);print([ellrank(E,2)[2],elltors(E)[1]])\n',text=True)
    assert out.strip()=='[1, 2]'
    return [G],[None,(F(0),F(0))]
L.generators=extra
if __name__=='__main__':
    for t,p in [((1,-41,-23),41),((2,-593,1),593),((2,-1,593),593)]:
        print('result',t,L.solve(t,p,120000 if p>100 else 3000))
