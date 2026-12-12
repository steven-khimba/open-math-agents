"""Independent extension check using the elementary reciprocal-loss bound."""
from fractions import Fraction
from sys import argv
from h2_3e19_charge_replay import next_rows, could_be_prime, prefix_states

def check(minimum):
    upper=Fraction(3**14,2**22)
    low=upper/(1+Fraction(1,2**257))
    visits=0
    peak=0
    def visit(ep,c,a,last):
        nonlocal visits,peak
        negative=sum(x%3==2 for x in ep)
        if c+negative<minimum:
            return
        visits+=1
        if not a<low:
            raise ValueError(('open',ep,c,a))
        floor=max(last,int(a/(upper-a)))
        stop=int((2*(len(ep)+c)+4)*low/(low-a))
        if floor>=stop:
            return
        if stop>=2**170:
            raise ValueError(('cutoff',ep,c,a))
        peak=max(peak,stop)
        for p,kids,j,_ in next_rows(ep,c,floor,stop):
            if could_be_prime(p):
                visit((ep-kids)|{p},c-j,a*Fraction(p+1,p),p)
    for ep,c,a in prefix_states(4095,13,low,upper):
        visit(ep,c,a,4095)
    print('minimum',minimum,'visits',visits,'peak',peak,'zero open')
if __name__=='__main__':
    check(int(argv[1]))
