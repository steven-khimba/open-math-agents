from linked_lines import *
if __name__=='__main__':
    for t,p in [((1,-41,-23),41),((2,-43,11),43),((8,-127,-1),127)]:
        print('result',t,solve(t,p,12000))
