# The large block can be selected without a radical hypothesis

Keep the size and bounded activity hypotheses of [Branch40](Branch40.md)
and ρ=max(1/2,1−δ). Drop the abc input. There is an **active
head X=q^e with log gcd(X,Y) ≫_B a** whose successor contains
≫_{B,δ} log a / log log a distinct simple Mersenne primes of index
above a^(1/4). Here Y=2^a+1 and all logs are binary. The exponent
e need not be one. This works also in the second case of
[Quadratic40](Quadratic40.md) and locates a large supplier rather
than bounding just the count. It uses apocsupply's
[desk note 3191853](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052)
on the vanishing norm case.

## Locating the block

Use the row classification in Quadratic40. Outside the at most
2B exceptional rows, the only rows with potentially large total
log are simple Mersenne blocks and their followers dividing Y.
Only 3 among the former divides Y. For the latter, each index is
prime and O(√a), so their total log is O(a/log a) by the prime
counting bound. Since the product of gcd(X,Y) over odd blocks
is Y, one exception satisfies log gcd(X,Y) ≫_B a.
Write X=q^e. Since q divides Y, j_q≤2, and any extra copies in
U beyond Y cost O(a^ρ) in log, by D+2|P|+log R in Branch40.

## The norm when the block may repeat

Apply the extraction in Branch40 to X+1, with X replacing q.
The estimates H ≪ a^ρ, K ≫_B a, K≤a+1 are unchanged, as the
odd part of X+1 divides U. Use the same J,m,li,ri,L as there.
The norm is divisible by gcd(X,Y)^m by the same resultant argument
over the residue ring modulo gcd(X,Y). The root Z^a works because
both X and Y vanish there. We claim

    m³ H ≫_B a.

Suppose m³ H=o(a) on a subsequence. A nonzero norm is impossible
since log gcd(X,Y) ≥ K−b−1−O(a^ρ), whereas the norm bound gives
an upper bound mH+K/4 on this log.

Use z,w from a vanishing factor and the notation F,t,s,ci,u of
Branch40. Then C ∏(d_i z^ri w^li−1)=1. Away from two all factors
are integral and hence units. For ri>0 each such factor is also
a unit above two, so the absolute norm is one. All its conjugates
have modulus at least d_i 2^(ri/m)−1, giving ri/m≤1. For ri<0
multiply the factor by z^(−ri) to obtain the algebraic unit
d_i w^li−z^(−ri), since d_i is odd. The same argument gives
−ri/m≤log(d_i+1). Thus Σ|ri|/m=O(H), Σ li=O(m) by K≤a+1,
and Σ|ci|=O(H+m). In particular u=O(H) directly from ci≥ri/m.

As in Branch40, F shares a root with 2^s T^m+1 and has a positive
root not shared with it. Collect all copies of the shared irreducibles
into A, writing F=A B₁ with two nonconstant coprime integer factors
by Gauss's lemma. Both degrees are O(m). The leading coefficient of
F has log absolute value O(H+m) by the displayed bounds, and each
root has modulus ≤2^(2+u). Expanding the factors by their roots
gives log coefficient heights O(mH), since their integer leading
coefficients divide that of F. The Sylvester determinant then gives

    0 ≤ log |Res(A,B₁)| ≪ m² H.

Yet t=floor(a/m) ≫ H and both evaluations at 2^t have absolute
value at least 2^(t−1) by their roots. Their product is 2^u q^e.
Hence their gcd contains a power of q at least 2^(t−1−u).
This gcd divides the nonzero resultant by the integral Bézout
identity. This contradicts m²H=o(t).

Now (O_B(b))^b ≥ m ≫_B (a/H)^(1/3), as required for the same
lower bound on b as in Branch40. At most B extracted primes are
non-Mersenne. In particular (X+1)/2 is composite with odd factors,
so X could not be a free head. To exclude an internal block too,
observe that half its successor has at least two distinct prime
factors, so cannot be its exact predecessor. Thus X is active.

[Small algebra checks](norm40.py) include proper gcds and a
vanishing norm in the [output](norm40.log). They check divisibility
and polynomial identities only, not the asymptotic argument.
