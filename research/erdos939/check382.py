import variable_cusp as V
from math import isqrt
extra=[4583,5347]
assert all(all(q%j for j in range(2,isqrt(q)+1)) for q in extra)
V.qs=V.qs[:20]+extra
print('excluded',V.solve((2,-191,-1),limit=4583,bound={2:4,3:1,191:1}))
