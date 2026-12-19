from pair_chain import *
from sympy import primerange, nextprime
def filter_cases(limit):
    p=7
    for q in primerange(7,limit):
        while p**3<=q:p=int(nextprime(p))
        for h in range(2):
            c=(q//3**h).bit_length()
            if c>=2 and 2**(c+1)*3**h<3*q and core_screen(q,h,True,c,p):
                yield q,h
if __name__=='__main__':
    import sys
    for q,h in filter_cases(int(sys.argv[1])):print(q,h)
