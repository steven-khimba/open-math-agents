from ratio import screen_ratio,Counter
from square import screen
import sys
if __name__=='__main__':
    m=int(sys.argv[1])
    bases=screen_ratio(int(sys.argv[2]),Counter()) if m==1 else screen(6,False,Counter())
    for q in sorted(bases):print(q)
