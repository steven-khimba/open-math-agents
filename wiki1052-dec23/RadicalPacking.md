# A fixed set of primes versus the radical, allowing arbitrary sharing

Let n be unitary perfect, m=ω(n), L=log rad(n) and e(q)=v_q(n).
Use natural logs and fix a finite set S containing 2. Denote by n_S
the full part supported on S. For each q dividing n put

    E(q) = ∏ ℓ^v_ℓ(e(q)) over odd ℓ in S dividing q^e(q)+1.

In particular E(q) divides e(q). As m tends to infinity,

    log n_S + m log m ≤ L + ∑ log E(q) + o(L).                 (1)

Using the external abc input below gives the stronger conclusion

    log n_S + ∑ log(e(q)/E(q)) ≤ L + o(L).                    (2)

Thus n_S ≤ rad(n)^(1+o(1)) even if arbitrarily many primes have
multiple suppliers. In particular the fixed positive excess considered
in [SplitRadical](SplitRadical.md) is impossible under this input.

## Distinct bases pay a factorial

Put D(q)=(q^e(q)+1)_S / E(q). By the lifting argument and the
[Subspace Theorem estimate](SplitRadical.md) there, for any ε>0,

    D(q) ≤ C(S,ε) q^(1+ε).

For S contained in {2,3}, D(q) divides q+1, so take ε=0 and C=2.
For each fixed D the possible q lie in at most C_S residue classes
modulo D. Indeed each odd ℓ^j exactly dividing D requires q^d ≡ −1
modulo ℓ^j for some d dividing (ℓ−1)/2. There are at most d roots
for each d, by simple lifting. At 2 the only possible class when
2 divides D is −1. Combine by the Chinese remainder theorem.

Label each class by the vector of valuations j_ℓ of D and its index
among the boundedly many classes. Give the label weight

    w = ∏_{ℓ in S} (1+j_ℓ)^2.

The sum of 1/w over all labels is bounded by a constant A_S.
In each label rank the selected primes increasingly from 1. A prime
of rank i≥2 satisfies q≥(i−1)D, hence i≤2q/D. For rank one use
the bound on D instead. In all cases

    log D ≤ (1+ε) log q − log i + O_{S,ε}(1).

There are at most A_S T pairs (label,i) with wi≤T. Hence the
product of the m observed values wi is at least m!/A_S^m.
Also j_ℓ=O_S(1+log q), by the initial valuation formulas. Concavity
of log therefore gives

    ∑ log w ≤ O_S(m log(2+L/m)) = o(L)

since L≥log(m!). Summing and using ∏ D(q)E(q)=2 n_S proves (1)
by taking ε arbitrarily small. For S contained in {2,3} the error
in (1) is O(m log(2+L/m)) without any deep input.

## Why the lift charges can be absorbed

Use only the weak bound log z ≤ 2 log rad(xyz) + C for coprime
x+y=z. This is the exponent-two case of the external
[OpenAI abc input](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean)
used in [Height](Height.md). The external proof has not been rebuilt
here. Since q^e(q)+1 divides 2n and n is even, applying the bound
to q^e(q)+1 gives e(q) log q ≤ 2L+C. Consequently

    ∑ log e(q) ≤ m log m + O(m log(2+L/m)) = m log m + o(L)

as an upper bound. Substitution in (1) proves (2). For S={2,3}
the explicit order of the error above also holds in (2).

## What near equality would require

If log n_S ≥ L−o(L) and L=O(m log m), then (1) forces
∑ log E(q) ≥ (1−o(1))m log m. Each E(q) ≤ O(m log m) by
the weak abc bound. Thus for every fixed δ>0 all but o(m) bases
must have E(q) ≥ m^(1−δ). For S={2,3} these bases must be
−1 modulo 3 with odd exponents divisible by large powers of 3.
By the quotient argument in SplitRadical each such base forces
distinct primes ≡1 modulo 3^i for every 2≤i≤v₃(e(q)).
They must all lie among the o(m) exceptional bases.

The estimates permit L much larger than log n_S. In particular
they supply no upper bound for a=v₂(n). The argument is written
mathematics. [Lean](RadicalPacking.lean) checks only spacing and
the single-class factorial inequality.
