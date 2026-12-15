"""Search the two remaining a=55 phases with PARI-certified factors.

The exact abundance enumerator is loaded unchanged.  Only its factor
certification callback is replaced for integers at least 2^64: a persistent
PARI session factors the integer and `isprime` proves every returned factor.
"""

from argparse import ArgumentParser
from functools import cache
from math import prod
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, Popen


DIRECTORY = Path(__file__).resolve().parent
MODULE = run_path(str(DIRECTORY / "erdos1052-fixed-exponent-abundance.py"))
ENUMERATE = MODULE["enumerate_unitary_perfect_numbers"]
SMALL_CERTIFIED_FACTORS = MODULE["certified_factors"]
ORIGINAL_CANDIDATE_ROWS = MODULE["candidate_rows"]


class PariFactorSession:
    def __init__(self):
        self.process = Popen(
            ["gp", "-q", "-f", "-s", "256M"], stdin=PIPE, stdout=PIPE, stderr=PIPE,
            text=True, bufsize=1,
        )
        self.large_values = 0
        self.large_primes = set()
        self.candidates = 0
        self.rejected_candidates = 0

    @cache
    def factors(self, value):
        self.large_values += 1
        print(f"PARI factoring {value}", flush=True)
        command = (
            f"f=factor({value});"
            "print(concat(vector(matsize(f)[1],i,"
            "Str(f[i,1],\"^\",f[i,2],\"^\",isprime(f[i,1]),\",\"))))\n"
        )
        self.process.stdin.write(command)
        self.process.stdin.flush()
        answer = self.process.stdout.readline().strip()
        if not answer:
            raise ArithmeticError(f"Empty PARI factorisation for {value}")
        factors = []
        for item in answer.rstrip(",").split(","):
            base, exponent, proved = map(int, item.split("^"))
            if proved != 1:
                raise ArithmeticError(f"PARI did not prove prime factor {base}")
            if base >= 2**64:
                self.large_primes.add(base)
            factors.append((base, exponent))
        factors = tuple(factors)
        if prod(base**exponent for base, exponent in factors) != value:
            raise ArithmeticError(f"PARI factorisation does not recompose: {value}")
        print(f"PARI factored {value}: {factors}", flush=True)
        return factors

    @cache
    def classify_prime_power(self, value):
        """Return (base, exponent), or None after a proved non-power rejection."""
        self.candidates += 1
        command = (
            f"n={value};my(root=0,k=0,psp=ispseudoprime(n),pr=0,rpr=0);"
            "if(psp,pr=isprime(n));"
            "if(!pr,k=ispower(n,,&root);if(k,rpr=isprime(root)));"
            "print(psp,\"^\",pr,\"^\",k,\"^\",root,\"^\",rpr)\n"
        )
        self.process.stdin.write(command)
        self.process.stdin.flush()
        answer = self.process.stdout.readline().strip()
        try:
            pseudoprime, prime, exponent, root, root_prime = map(int, answer.split("^"))
        except ValueError as error:
            raise ArithmeticError(f"Unexpected PARI classification: {answer!r}") from error
        if prime == 1:
            result = (value, 1)
        elif exponent >= 2 and root_prime == 1 and root**exponent == value:
            result = (root, exponent)
        else:
            if pseudoprime != 0 and prime != 0:
                raise ArithmeticError(f"Unresolved PARI classification for {value}")
            result = None
        if result is None:
            self.rejected_candidates += 1
            if self.rejected_candidates % 100 == 0:
                print(
                    f"PARI rejected {self.rejected_candidates} certified composite "
                    f"non-power candidates; last={value}",
                    flush=True,
                )
        else:
            print(f"PARI accepted candidate row {value}: {result}", flush=True)
        return result

    def close(self):
        if self.process.poll() is None:
            self.process.stdin.write("quit\n")
            self.process.stdin.flush()
            self.process.wait()
        error = self.process.stderr.read().strip()
        if error:
            raise ArithmeticError(f"PARI error: {error}")


PARI = PariFactorSession()


@cache
def certified_factors(value):
    if value < 2**64:
        return SMALL_CERTIFIED_FACTORS(value)
    return PARI.factors(value)


ENUMERATE.__globals__["certified_factors"] = certified_factors


def candidate_rows(*arguments, **keywords):
    """Filter large scanned integers by certified prime-power status."""
    for row, base in ORIGINAL_CANDIDATE_ROWS(*arguments, **keywords):
        if base is not None or row < 2**64:
            yield row, base
            continue
        classification = PARI.classify_prime_power(row)
        if classification is not None:
            certified_base, _ = classification
            yield row, certified_base


ENUMERATE.__globals__["candidate_rows"] = candidate_rows

CASES = {
    # The simple 3-column is full.  Seed valuations force repeated rows at
    # 11, 683 and 48,912,491; the 5-row is repeated by this phase split.
    "simple3": {
        "fixed": (3,),
        "minima": {5: 2, 11: 2, 683: 2, 48_912_491: 2},
    },
    # The 5-row is simple.  The 3-row has exponent at least three, and the
    # two seed copies of 11 force a repeated 11-row.
    "simple5": {
        "fixed": (5,),
        "minima": {3: 3, 11: 2},
    },
}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=(*CASES, "selftest"))
    arguments = parser.parse_args()
    try:
        if arguments.case == "selftest":
            prime = 86_838_678_267_849_263_090_496_272_473
            composite = 1_118_188_297_265_884_800_091_438_088_428_449_831
            assert PARI.classify_prime_power(prime) == (prime, 1)
            assert PARI.classify_prime_power(prime**2) == (prime, 2)
            assert PARI.classify_prime_power(composite) is None
            print("PARI prime/prime-power/composite-non-power self-test passed")
            return
        solutions, states = ENUMERATE(55, **CASES[arguments.case])
        print(
            f"a=55, {arguments.case}: states={states}, solutions={solutions}, "
            f"PARI values={PARI.large_values}, large primes={len(PARI.large_primes)}, "
            f"candidate classifications={PARI.candidates}, "
            f"rejected={PARI.rejected_candidates}",
            flush=True,
        )
    finally:
        PARI.close()


if __name__ == "__main__":
    main()
