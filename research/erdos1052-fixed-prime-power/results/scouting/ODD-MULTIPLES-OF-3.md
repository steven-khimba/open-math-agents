# Odd multiples of 3 for the (3^{11}) core

There is no unitary perfect number with repeated odd part (3^{11}) and odd (a) divisible by 3. This is a computer-assisted subcase of the exact Left to Solve step.

The forced core forest is ({7,17,67,83,331,661}). Its abundance including (3^{11}) is (8192/6561=2^{13}/3^8). The seed forest consequently supplies eight factors of 3 and (a-12) factors of 2. A prime in the seed forest may not be in the core forest. Each simple prime is demanded exactly once, and all prime factors other than 2 and 3 of a successor (p+1) are members of its own forest.

## (9mid a)

The divisor (2^9+1=3^3cdot19) of the seed forces (19) and its child (5). The seed and (5+1) use at least four of the eight factors of 3. Fold (19,5) into the initial abundance and exclude them from the residual forest. The gap search with capacity four puts the odd-part abundance at or below (2-2^{-90}) whenever it is below 2. Therefore (ale90).

## (3mid a) and (9
mid a)

Write (a=3m) with (m) odd and (3
mid m). The two factors
[
N_1=2^m+1,qquad N_2=2^{2m}-2^m+1
]
both have 3-adic valuation one. Their simple-prime forests (S_1,S_2) are disjoint by uniqueness of the demand for each simple prime. Write
[
N_i ho(S_i)=2^{eta_i}3^{gamma_i},quad
k_1=m-eta_1,quad k_2=2m-eta_2,quad W_i=3^{gamma_i}/2^{k_i},
]
where (ho) is the product of ((p+1)/p). Then (gamma_1+gamma_2=8), both (gamma_ige1), and (k_1+k_2=12). Also (ho(S_1)ho(S_2)<6561/4096) by the full balance.

For (mge46), (1<W_1<2) and (31/32<W_2<2). For (1legamma_2le7), the largest value (3^{gamma_2}/2^k) below 1 is at most (243/256<31/32). Thus both (k_i=lfloorlog_2(3^{gamma_i})floor). Testing the seven possible pairs against (k_1+k_2=12) leaves ((1,7),(2,6),(4,4)) and their reversals. Select a forest with smaller (gamma_i). Its remaining successor factors of 3 have total at most (gamma_i-1), since (N_i) already supplies one. Its target (W_i) is (3/2,9/8), or (81/64), with residual capacity 0, 1, or 3 respectively.

The actual (ho(S_i)) is (W_i/(1+2^{-m})) or (W_i/(1-2^{-m}+2^{-2m})). In both cases its distance from the target is strictly less than (2^{1-m}le2^{-45}). The three search bands of radius (2^{-45}) about those targets contain no residual forest abundance. This rules out (mge46).

## Replay

Compile the GMP variant and run these four searches. The same soundness argument for the original search applies, with directed rounding for the asymmetric upper and lower limits.

```sh
clang++ -O3 -Wno-deprecated-literal-operator -std=c++20 \
  -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib \
  gap_split_seed.cpp -lgmpxx -lgmp -o gap_split_seed
./gap_split_seed 11 90 5000000 0 1 0 5
for w in 1 2 4; do
  ./gap_split_seed 11 45 1000000 0 1 0 0 "$w"
done
python3 verify_split_seed.py
```

The finite replay verifies every remaining (a), including the exact balance failures at (a=3,9), and uses integer division and trial primality on all collision paths. The gap computations are executable checks outside Lean.
