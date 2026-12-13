from linked_lines import solve
for t,p,I in [((2,-3,211),211,(0,1,2)),((41,-31,-1),41,(1,2)),((2,-11,59),59,(0,1,2)),((1,-1297,1),1297,(0,1))]:
    print('result',t,solve(t,p,120000 if p>1000 else 12000,I))
