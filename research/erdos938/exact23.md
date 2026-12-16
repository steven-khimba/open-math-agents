# An exhaustive check of the first 23-family progression

This reproduces the example reported by Wouter van Doorn in the
[23 November update](https://www.erdosproblems.com/forum/thread/938).
The contribution here is the independent verification. This one example
is consistent with either answer to #938.

Take x=15191131279719638885. The three terms, in increasing order, are

    230770469557676433331769722835925487689  = (x−2)²
    230770469557676433362151985395364765456  = (x−1)²
    230770469557676433392534247954804043223  = x²−2 = 23³ · 137720427724123513².

Each is powerful, with common gap 30382262559439277767. Call the
terms L,M,U. Every positive powerful integer is of the form a²b³:
at each prime absorb an even exponent into a², and for odd exponents
first remove three copies of the prime. Conversely all these products
are powerful. The search allows repeated representations.

## Why the searches are exhaustive

For any positive cutoffs A,B with (A+1)²(B+1)³≥U, every candidate
strictly between L and U has a≤A or b≤B. For fixed b the products
increase strictly with positive a, and vice versa. A balanced choice
costs O(U^(1/5)) integer root calculations, or O(x^(2/5)) in terms
of the Pell coordinate. No squarefreeness test is needed.

1. [C++](exact23.cpp) takes A=B=47058279 and finds the last allowed
   factor below U in each row by binary search. It descends to L,
   avoiding overlap in the second pass. All integer products fit in
   unsigned 128 bits. The maximum tested square and cube are bounded
   by x² and 6500000000000³. Products of square and cube are formed
   only after the quotient bound. [The scan](exact23-cpp.log) found
   one interior representation, a=x−1 and b=1.
2. [Python](exact23.py) regenerates x by eleven steps of the norm-two
   recurrence, uses A=60048216 and B=40000000 and searches upwards
   from L. Python integers have arbitrary precision. The cube-root
   estimate is checked by exact bracketing before use. The [result](exact23-python.log)
   agrees with the upper-endpoint scan.
3. [Lean](Exact23.lean) checks both row directions at each index up to
   the balanced cutoff. For a fixed multiplier d and exponent e it
   guesses r and checks r^e d≤L. It also checks that the next product
   is at least U, or equals M with the following product at least U.
   These integer inequalities suffice for any guess. The correctness
   proof makes no assumption on floating-point accuracy. The proof
   of clean_of_check takes the Boolean result as a hypothesis. Running
   the compiled verifier is separate from kernel reduction.

The [LTS H2 formulation](https://wiki.lefttosolve.com/api/frontier/Erdos938.erdos_938)
asks for a single B bounding the last term of every such progression.
The theorem lower_bound in Exact23.lean shows that this B must be at
least U if the check passes. This is a lower bound on any proposed
upper bound, not an upper bound or a proof of infinitude.

## Replay

From this directory with the shared toolchain on macOS, run

```sh
clang++ -O3 -std=c++17 exact23.cpp -o /tmp/e938_exact23
/tmp/e938_exact23
python3 exact23.py
bash check.sh Exact23
bash check23.sh
```

The Python and C++ assertions must be enabled. As additional controls,
running the C++ program with arguments 11427 and 2984191388685 gives
the unwanted terms for the first two 7-family candidates. Count distinct
values, since b need not be squarefree.

[Regression tests](exact23_controls.py) compare the C++ scan with the
full Cartesian product for x from 4 through 200 and check both known
7-family failures. Run `python3 exact23_controls.py /tmp/e938_exact23`
to reproduce the [control results](exact23-controls.log).

The [compiled Lean run](exact23-final.log) returned true on all four
contiguous chunks covering 1 to 47,058,279. This executes 94,116,558
integer row predicates. The [kernel audit](exact23-proof.log) is separate:
it verifies the arithmetic constants, the implication from successful
tests to the interval condition, and the implication for an H2 bound.
It does not evaluate all the row predicates inside the kernel.
