from residual1302 import extra
import variable_cusp as V
V.generators=extra
t=(1,-1103,-1)
print('excluded',V.solve(t,{2:0,1103:1},limit=151))
