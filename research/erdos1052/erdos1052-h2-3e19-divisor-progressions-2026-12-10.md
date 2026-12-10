# Odd-divisor progressions excluded for 3¹⁹

The [saved certificates](../../experiments/reports/h2_3e19_divisor_progressions.json) exclude 75 further infinite progressions for a unitary perfect candidate with unique repeated odd prime power \(3^{19}\). Each certificate fixes \(v_2(a)=t\) and an odd divisor \(d\) of \(a\), where \(a=v_2(n)\). Its seed primes divide \(2^{2^t d}+1\), so they also divide the binary seed for every odd multiple of \(2^t d\). The certified successor collision applies to every such multiple.

There are 43 witnesses at \(t=0\) and 32 at \(t=2\). At \(t=0\) this covers all odd prime divisors through 199 except 3 and 199, and also covers \(9\mid a\). Some progressions overlap previously certified individual witnesses.

Run the exact replay from the repository root:

    python3 -B experiments/h2_fermat_partial_collisions.py experiments/reports/h2_3e19_divisor_progressions.json

Discovery uses finite search and factorisation time budgets. The saved witnesses can be checked independently of those budgets.
