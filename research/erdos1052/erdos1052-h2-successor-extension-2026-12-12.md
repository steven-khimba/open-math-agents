# Three restrictions on the sole repeated odd prime power

Assume a unitary perfect N with A = v₂(N) ≥ 14 and sole repeated odd prime
power z^e, e ≥ 3. Use the [earlier table and odd-divisor tests](erdos1052-terminal-prime-bounds.md#further-exponent-restrictions-on-the-nine-bases).
The following extensions are local arithmetic checks. They do not bound A.

* **53.** The earlier table gives 2^10 dividing e and simple 5 supplied
  by the binary seed. For each t from 10 to 17, [NathanNT's PR
  274749](https://github.com/lefttosolve2/open-math-agents/pull/274749)
  gives a path from a prime divisor of 53^(2^t)+1 to a simple prime
  different from 5 whose successor also supplies 3. If v₂(e) = t,
  the initial divisor is forced since e/2^t is odd. This would supply
  simple 3 twice. Thus **2^18 divides e**.
* **5, e odd.** If 103 divides e then the prime (5^103+1)/6 is forced.
  Its successor supplies 11, whose successor supplies 3, already supplied
  by 5^e+1. All prime divisors of e are 1 modulo 6 and at least 103 by
  the earlier test. Now **each is at least 109**.
* **11, e = 2m with m odd.** If 97 divides m then the prime
  (11^194+1)/122 is forced. Its successor supplies 1993, then the
  successive primes 997 and 499 are forced. Since 499+1 = 500 is
  divisible by 25, this contradicts simplicity of 5. The earlier test
  gave prime divisors of m at least 97. Now **each is at least 101**,
  so **e ≥ 202** in this case.

Each path uses only simple odd primes distinct from z. Run from this directory

    python3 -B erdos1052-sole-core-exponent-phases.py
    python3 -B erdos1052-odd-core-divisors.py
    gp -q -s 256M erdos1052-h2-successor-extension.gp

Check for all ten OK lines and no errors. PARI isprime checks primality.
This replay checks the arithmetic independently of the submitted Lean proof.

## What the December 12 manuscripts could change

[Theorem A of the abc manuscript](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf)
would suffice with epsilon = 1/2 for both the [separated case](erdos1052-separated-even-stem.md)
and [single return](erdos1052-even-fork-return-height.md) with fixed exterior.
The logarithmic qualities tend to e ≥ 2 and infinity respectively, so
eventually exceed 3/2 at unbounded height. This is conditional on the
manuscript. Both arguments use a growing repeated base. For fixed z the
triple 1 + z^e = z^e + 1 gives no comparable gain when the right side is
squarefree. See the [earlier radical analysis](erdos1052-abc-conditional-new.md).
