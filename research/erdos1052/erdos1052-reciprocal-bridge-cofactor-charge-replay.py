#!/usr/bin/env python3

from sympy import factorint, isprime, n_order

q = 225503
e = 823

assert isprime(q)
assert n_order(13, q) == 2 * e
assert (pow(13, e, q * q) + 1) % q == 0
assert (pow(13, e, q * q) + 1) % (q * q) != 0

G = (13**e + 1) // (2 * q)
assert G % 3 == 2
assert G % 2 == 1
assert pow(13, e, 823) + 1 == 14
assert factorint(1 + 2 * 1646) == {37: 1, 89: 1}
assert isprime(1 + 5 * 1646)
ell_floor = 8231
assert n_order(13, 16493) == 217
assert pow(13, e, 16493) != 16492

output_floor = 3**5 * 29 * ell_floor
assert output_floor == 58003857
assert 13**9 == 10604499373
assert 2**8 * output_floor == 14848987392
assert 13**9 < 2**8 * output_floor

assert (13**e + 1) % 7 == 0
assert (13**e + 1) % 49 != 0
repeated_seven_output_floor = 7 * output_floor
assert repeated_seven_output_floor == 406026999
assert 3 * 9 * 13**9 == 286321483071
assert e * repeated_seven_output_floor == 334160220177
assert 3 * 9 * 13**9 < e * repeated_seven_output_floor
assert 3 * 10 * 13**10 > e * repeated_seven_output_floor

assert n_order(2, 13) == 12

print("reciprocal bridge cofactor charge replay: ok")
