import ast
import json
import shutil
import subprocess
from collections import Counter
from math import gcd, isqrt, prod


def signed(m):
    t = 2 ** ((m + 1) // 2)
    return 2**m + 1 + t, 2**m + 1 - t


def primes(ceiling):
    return [p for p in range(3, ceiling + 1, 2)
            if all(p % q for q in range(3, isqrt(p) + 1, 2))]


def replay(ceiling):
    with subprocess.Popen([shutil.which("gp") or "/opt/homebrew/bin/gp", "-fq"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          text=True, bufsize=1) as gp:
        def command(statement):
            gp.stdin.write(statement + "\n")
            gp.stdin.flush()
            return ast.literal_eval(gp.stdout.readline().strip())

        def exact_factors(value):
            parts = command(
                f"F=factor({value});print(vector(matsize(F)[1],i,[F[i,1],F[i,2]]));"
            )
            assert prod(p**e for p, e in parts) == value
            return dict(parts)

        assert command("default(factor_proven,1);print(default(factor_proven));") == 1
        for m in primes(ceiling):
            if m < 9:
                continue
            plus, minus = signed(m)
            assert gcd(plus, minus) == 1
            factors_plus, factors_minus = exact_factors(plus), exact_factors(minus)
            q_plus, q_minus = max(factors_plus), max(factors_minus)
            if m % 8 in (5, 7):
                candidates_plus = [q for q in factors_plus if q != 5 and q % 3 == 2]
                candidates_minus = [q for q in factors_minus if q != 5 and q % 3 == 2]
                assert candidates_plus and candidates_minus
                u, v = max(candidates_plus), max(candidates_minus)
                if q_minus <= (4*m+2)*(u-1) and q_plus <= (4*m+2)*(v-1):
                    print(json.dumps({"m": m, "method": "phase", "q_plus": u, "q_minus": v,
                                      "forced_below": min(u,v), "common_receivers": {3:1}}),
                          flush=True)
            cofactor_plus, cofactor_minus = plus // q_plus, minus // q_minus
            if 256 * max(cofactor_plus, cofactor_minus)**2 > 2**m:
                continue
            common = {
                r: e for r, e in exact_factors(gcd(q_plus + 1, q_minus + 1)).items()
                if r > 2
            }
            if common:
                print(json.dumps({"m": m, "method": "giant", "q_plus": q_plus, "q_minus": q_minus,
                                  "M_plus": cofactor_plus, "M_minus": cofactor_minus,
                                  "forced_below": min(q_plus, q_minus),
                                  "common_receivers": common}), flush=True)
        gp.stdin.write("\\q\n")
        gp.stdin.flush()


if __name__ == "__main__":
    replay(211)
