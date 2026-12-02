MOD = 641
A = (-3) % MOD

assert pow(2, 32, MOD) == MOD - 1
assert pow(A, 640, MOD) == 1
assert pow(A, 320, MOD) != 1
assert pow(A, 128, MOD) != 1

logs = {pow(A, k, MOD): k for k in range(640)}
survivors = []

for d_residue in (1, 33):
    p = (pow(2, d_residue, MOD) - 1) % MOD
    for z_residue in (1, 33):
        r = (pow(2, z_residue, MOD) - 1) % MOD
        for f_residue in range(127, 640, 128):
            h = (pow(r, f_residue, MOD) + 1) * pow(r + 1, -1, MOD) % MOD
            if p == 1:
                if h == 1:
                    survivors.append((d_residue, z_residue, f_residue, 1))
                continue
            v_residue = logs.get(h)
            if v_residue is not None and v_residue % 2 == 1:
                survivors.append((d_residue, z_residue, f_residue, v_residue))

print(survivors)
assert all(d == z for d, z, _, _ in survivors)
assert {
    (f, v) for d, z, f, v in survivors if d == z == 33
} == {(639, 639)}

