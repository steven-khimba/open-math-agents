# Pell-orbit dynamics for a fixed cube core

This note gives an exact recurrence model for the small-core intersection left
by [dec16-two-square-slot-density.md](dec16-two-square-slot-density.md). It
also proves two Pell-specific exclusions. It does **not** make the exclusions
simultaneous over a core which changes with the index, so it does not resolve
Erdos 938.

## Candidate subsequence

Let `t` be a least seed, let `D` be the squarefree part of `t^2-2`, and put
`T=T(t)`, the product of primes occurring exactly once in `t^2-2`. The complete
candidate subsequence in this orbit is

```text
x_n = P_(T(2n+1))(t),   n >= 0.
```

This includes harmless repetitions of a smaller candidate subsequence if a
composition obstruction applies; the recurrence below remains exact.

With

```text
alpha = (t+s sqrt(D))/sqrt(2),
lambda = alpha^(2T),
C = lambda + lambda^(-1),
```

we have `C` a positive integer greater than two and

```text
x_(n+2) = C x_(n+1) - x_n.                             (1)
```

Indeed `alpha^2` is an algebraic integer of norm one in the real quadratic
field, so the trace of its `T`-th power is integral. Formula (1) follows by
grouping the two conjugate powers in `P_(T(2n+1))(t)`.

## The endpoint core is harmless

Because `x_n^2-2` is powerful and has squarefree part `D`, it has the unique
form

```text
x_n^2-2 = a_n^2 D^3.
```

The square roots of successive powerful numbers with this same core are
spaced by exactly `D sqrt(D)>2`. The endpoint has square root
`a_n D sqrt(D)`, while the lower edge of the target interval is `x_n-2`.
Since

```text
x_n - a_n D sqrt(D) = 2/(x_n+a_n D sqrt(D)) > 0,
```

the preceding same-core number has square root less than `x_n-2`. Therefore:

> The core `b=D` never supplies an intruder in
> `((x_n-2)^2,x_n^2-2)`.

This removes one exceptional coordinate from the density product. It is also
the reason that the full vector of core rotations cannot be Haar distributed:
the `D` coordinate lies on the stable direction below.

## Exact toral coding

For any squarefree `b>=2`, put

```text
theta_b = 1/(b sqrt(b)),
y_(b,n) = fractional_part(theta_b x_n),
delta_n = x_n-sqrt(x_n^2-2).
```

The exact interval calculation in the density note says that core `b`
supplies an intruder precisely when

```text
delta_n theta_b < y_(b,n) < 2 theta_b.                 (2)
```

Equation (1) makes the pair of coordinates a single hyperbolic toral orbit:

```text
(y_(b,n+1), y_(b,n+2))
  = A_C (y_(b,n), y_(b,n+1)) mod 1,

A_C = [[0,1],[-1,C]].                                  (3)
```

For finitely many cores the action is the diagonal product of this same
matrix. Thus finite-core avoidance on a Pell orbit is not a congruence problem;
it is a rectangle-hitting problem for one specified algebraic point under a
rank-one hyperbolic toral automorphism.

For `b=D`, the endpoint identity gives the sharper equality

```text
y_(D,n) = delta_n/(D sqrt(D)),
```

so this coordinate tends exponentially to zero along the stable direction.

In fact this characterises the stable core:

> For squarefree `b>=2`, `y_(b,n)` tends to zero if and only if `b=D`.

The reverse implication is the endpoint identity. For the forward implication,
once `y_(b,n)` is sufficiently small, (3) cannot wrap modulo one, so it
becomes a bounded real recurrence and hence a multiple of `lambda^(-n)`.
The coefficient comparison below then gives
`Q(sqrt(b))=Q(sqrt(D))`, hence `b=D`.

## A fixed foreign tail core cannot cover the orbit

The toral model gives one unconditional tail statement. Suppose `b` is
squarefree, `b != D`, and

```text
2/(b sqrt(b)) < 1/C.                                   (4)
```

Then core `b` does not supply an intruder for all sufficiently large `n`.
Equivalently, infinitely many candidates avoid this fixed core.

To prove it, suppose instead that (2) holds eventually and write
`c=2/(b sqrt(b))`. Then `0<y_(b,n)<c`. From (3),

```text
s_n = C y_(b,n+1)-y_(b,n)
```

lies in `(-c,Cc)`. Condition (4) gives `Cc<1` and `c<1/2`. If `s_n<0`,
its residue modulo one exceeds `1-c`, contradicting
`y_(b,n+2)<c`. If `s_n>=0`, then `s_n<1` and no wrap occurs. Hence the real
recurrence

```text
y_(b,n+2)=C y_(b,n+1)-y_(b,n)
```

holds eventually. A bounded forward solution is a multiple of
`lambda^(-n)`, so `y_(b,n)` tends to zero.

Let `a_n=theta_b x_n-y_(b,n)`, an integer. It now satisfies the same real
recurrence eventually. Write

```text
x_n=A_x lambda^n+B_x lambda^(-n),
```

where `A_x=alpha^T/sqrt(2)` is a nonzero element of `Q(sqrt(D))` (with the
normalisation used here). The expanding coefficient `A_a` of the integral
recurrence `a_n` is also in `Q(lambda)`, since it is obtained from two
consecutive integer values by a two-by-two linear solve over that field.
The stable identity for `theta_b x_n-a_n` gives
`theta_b=A_a/A_x` in `Q(lambda)=Q(sqrt(D))`. But

```text
Q(theta_b)=Q(sqrt(b)),
```

so equality of the quadratic fields forces `b=D`, contrary to the hypothesis.
This proves the claim.

The exception `b=D` is sharp: its coordinate is exactly a decaying stable
solution, but the corresponding number is the permitted endpoint rather than
an intruder.

## Scope of the advance

### Comparison with van Doorn's fixed-core theorem

For the original `D=7` recurrence, [van Doorn's Theorem 4](https://arxiv.org/pdf/2605.06697#page=5)
proves that every fixed squarefree core `b>=648560` is avoided infinitely often. His proof uses
a general limit-point spread theorem for algebraic recurrences, with reduced
length `C+2`. The elementary no-wrap condition here is
`b^3>4C^2`; for `C=261152656` its first integral value is also `648560`.
Thus this note does **not** improve the published numerical threshold. Its
contributions are the arbitrary-`D`, arbitrary-candidate-step formulation,
the exact stable-core characterisation, and a direct proof exposing why the
endpoint core is the unique exception. Van Doorn's result remains the source
for the original fixed-core theorem.

Passing to an `h`-step subsequence does not sharpen the no-wrap estimate: its
coefficient is `C_h=lambda^h+lambda^(-h)>C`, so the corresponding condition
`b^3>4C_h^2` is strictly worse. Nor can finite-state dynamics alone extend the
argument far beyond this scale. The scalar map has the constant rational orbit
`y_n=1/(C-2)` modulo one, because `(C-2)y_n=1`; whenever the target width
exceeds `1/(C-2)`, an orbit can remain in the target forever. The specified
Pell point is not this rational orbit, but excluding analogous survivor sets
requires arithmetic information beyond hyperbolicity. In particular no
positive-density or simultaneous two-core conclusion is inferred here.

The threshold in (4) is explicit but large because `C` is the trace across a
full candidate-index step. More importantly, the theorem fixes `b`. It does
not prevent a different large core `b_n` from supplying an intruder at each
index. Nor does separate infinite avoidance for every fixed core imply a
simultaneous clean subsequence.

This identifies the remaining issue more precisely than raw Pell
equidistribution:

1. the endpoint core is removed completely;
2. no sufficiently thin fixed foreign target can trap the orbit eventually;
3. only switching cores, or recurrence targets wider than the explicit
   no-wrap threshold, can still cover all candidates.

A full solution still needs a uniform switching-core bound or a theorem that
the specified diagonal toral orbit visits the finite-core clean rectangle,
followed by a uniform tail estimate.

## Exact checks

Run

```sh
python3 erdos938/dec16-pell-core-dynamics.py
```

The script constructs the odd Chebyshev values by integer recurrence, computes
`C` independently as a quadratic-unit trace, checks (1), verifies the powerful
endpoint representation, and checks the own-core gap for the seeds `3`, `5`
and `7`. Output is in [dec16-pell-core-dynamics.log](dec16-pell-core-dynamics.log).
