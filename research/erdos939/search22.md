# Exhaustive search through 10²²

Build and run in this directory, with assertions enabled.

    clang++ -O3 -std=c++17 -pthread double22.cpp -o double22
    clang++ -O3 -std=c++17 -pthread parallel22.cpp -o parallel22
    ./double22 22 3 > double22.log
    ./parallel22 21 > parallel21.log
    ./parallel22 22 > parallel22.log
    python3 controls22.py
    python3 parallel_controls.py
    python3 search22-check.py

A primitive triple has two odd terms and one even term divisible by 16. The odd terms are distinct since otherwise coprimality forces both to equal 1 and their sum is 2. Thus either the sum or the absolute difference of two distinct odd terms must belong to the even list.

The first generator enumerates prime powers with exponents at least four in increasing order of primes. The largest possible prime is below 316228. Odd terms are grouped modulo 16. For differences the two residues must coincide. For sums they must add to 16. Consequently the quotient of the even candidate by 16 is the difference of the truncated quotients or their sum plus one. The two bit filters test this quotient modulo 2²⁶−1 and 2²⁴−1. Neither filter can reject a member of the even list. Every survivor is checked by exact binary search and gcd.

The second generator writes each eligible integer uniquely as t⁴K, where each prime in K has exponent 5, 6 or 7 according as its original exponent is 1, 2 or 3 modulo four. Its largest possible kernel prime is below 25119. The test partitions odd terms modulo 16·81. If an even candidate is divisible by 3 it must be divisible by 81. Shared small prime factors are forbidden. A multiplicative hash modulo 2⁶⁴ tests sums and both signs of differences before exact arithmetic. Multiples of 5 and 7 must be multiples of 625 and 2401 respectively. The exact test uses unsigned 128-bit arithmetic. Even 10²² times the largest prime used by the first recursion fits within 128 bits. The hash deliberately wraps, with identical wrapping on construction and query.

Both generators include 1. The Python cross-check counts by integer fourth roots, including the number of residue-compatible unordered pairs. The controls bypass the generators with synthetic inputs and check the returned matches against direct enumeration. These checks are computational, outside Lean.

Both searches finished with zero primitive solutions. Of 2,671,046 values, 2,005,447 were even. The first search examined 60,616,293,958 residue-compatible pairs, with 1,713,091 exact nonprimitive matches. The second performed 1,495,625,456 exact lookups. The counts passed search22-check.py. Together with D ≥ 1303 this implies (c/R^(6/5))¹⁰ > 10²² · 5212³ > 2065¹⁰ for any solution.
