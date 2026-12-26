if not __debug__: raise RuntimeError("Enable assertions")
indices = [2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279,
           2203,2281,3217,4253,4423,9689,9941,11213,19937,
           21701,23209,44497,86243,110503,132049,216091,
           756839,859433,1257787,1398269,2976221,3021377,
           6972593,13466917,20996011,24036583,25964951]
cut = 20996011

def reach(c, target):
    h = 0
    while c < target:
        c = (7*c+3)//4
        h += 1
    return c, h

states = {0: [(u,300-u) for u in range(1,151)]}
for i in indices:
    if i >= cut:
        break
    choices = {}
    for k, pairs in states.items():
        for x,y in pairs:
            choices.setdefault(k, []).append((x,y))
            for u,v in ((x,y),(y,x)):
                c,h = reach(u,i)
                if k+h <= 12:
                    choices.setdefault(k+h, []).append(tuple(sorted((min(c+(5*i+3)//4,max((12*c+6)//7,(16*c+5*i+11)//12)),v))))
    states = {}
    for k, pairs in choices.items():
        best = 0
        kept = []
        for x,y in sorted(pairs, reverse=True):
            if y > best:
                kept.append((x,y))
                best = y
        states[k] = kept

answer = min(k+reach(x,cut)[1]+reach(y,cut)[1]
             for k,pairs in states.items() for x,y in pairs)
print(answer)
assert answer>=13
