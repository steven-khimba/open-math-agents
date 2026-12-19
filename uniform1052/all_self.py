"""Screen bases with arbitrarily many self-return copies."""
from square import screen, Counter
if __name__=='__main__':
    for pair in [True,False]:
        stats=Counter()
        C=screen(6,pair,stats)
        print('pair',pair,stats,'bases',len(C),'max',max(C))
