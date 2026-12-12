# Erdős 935 · Powerful parts of consecutive products

**Lean formalisation and integration by [Steven Kearney](https://github.com/steven-khimba), with OpenAI Codex** · 12 December 2026

[All three theorems](All935.lean) · [Lean audit](All935.log) · [Statement checks](Compare935.log) · [Problem](https://www.erdosproblems.com/935) · [Citation](CITATION.cff)

Let $M=n(n+1)\cdots(n+\ell)$ and let $Q_2(M)$ be the product of the full prime powers in $M$ whose exponents are at least two. The three answers are yes.

1. For each fixed $\ell\ge1$ and every $\varepsilon>0$, eventually $Q_2(M)<n^{2+\varepsilon}$.
2. For each fixed $\ell\ge2$, the ratio $Q_2(M)/n^2$ exceeds every fixed bound infinitely often.
3. For each fixed $\ell\ge2$, the ratio $Q_2(M)/n^{\ell+1}$ tends to zero.

Parts (i) and (iii) apply [OpenAI’s compiled abc theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean). The three final declarations take no conjecture as a hypothesis. Part (ii) uses the existing Pell equation argument.

## Proof of part (i)

Write $r(M)$ for the product of the distinct prime divisors of $M$. The inequality $Q_2(M)r(M)^2\le M^2$ follows prime by prime. A prime of exponent one contributes exponent two on both sides. For an exponent $e\ge2$, the comparison is $e+2\le 2e$.

We need a lower bound for $r(M)$. The proof constructs a polynomial adapted to the integers $0,-1,\ldots,-\ell$. It uses the following two facts.

* [Shift935](Shift935.lean) derives $z\le K_{k,\delta}\,r(z(z-k))^{1+\delta}$ for any fixed nonzero integer $k$, any $\delta>0$ and all $z>|k|$. Divide the additive relation by the common gcd before using abc. That gcd divides $k$, and the primes introduced by the fixed difference cost at most a constant.
* [Fold935](Fold935.lean) and [Poly935](Poly935.lean) give integer polynomials $P,U$, with $P$ of degree $D>0$ and positive leading coefficient, $U\ne0$ of degree at most $D+1$, and $P(P-k)\mid U^m$. Every prescribed integer is a root of $U$.

For the second fact, start with $P=X$, $k=1$ and $U=X(X-1)$. To add a point $w$ that is not already a root of $U$, order $0,k,P(w)$ as $a<b<c$. Define

$$g(X)=(X-a)^{b-a}(X-c)^{c-b}.$$

Then $g(b)\ne0$ and $g'(b)=0$. Write $g-g(b)=(X-b)^2R$. Replace $P$ by $g(P)$ and $k$ by $g(b)$. The new auxiliary polynomial can be taken to be $U(P-P(w))R(P)$, where the three factors are multiplied. It retains all previous roots and gains $w$. If $d=\deg g$, its degree is at most $(D+1)+D+(d-2)D=dD+1$. The old divisibility and the factorisation of $g-g(b)$ give the new divisibility after raising the auxiliary polynomial to a sufficiently large power.

[Divide935](Divide935.lean) removes the $\ell+1$ prescribed linear factors from $U$, leaving a nonzero polynomial of degree $t\le D-\ell$. For large $n$, [Glue935](Glue935.lean) applies the shift estimate at $z=P(n)$ and bounds the remaining factor by a constant times $n^t$. Thus

$$ n^D \ll (r(M)n^t)^{1+\delta}. $$

Combining this with $M\le(2n)^{\ell+1}$ gives $Q_2(M)\ll n^{2+2D\delta/(1+\delta)}$. Choose $\delta$ small enough to leave room for the constant. [Finish935](Finish935.lean) performs the comparison with integer powers. Constants may depend on the fixed block length and the chosen exponent.

## Provenance

The radical estimate is part of the Granville–Langevin approach. See P. Ribenboim, *Finite sets of binary forms*, Publ. Math. Debrecen 68 (2006), Lemma 4.2, and the [working report for 935](https://www.erdosproblemaday.com/report/935). Max Guillabert previously [formalised the implications from abc for (i) and (iii)](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000057). The polynomial construction here was developed separately. No priority claim is made for those implications.

[Pell935](Pell935.lean) adapts [Daniel Veljjanoski’s Lean proof](https://github.com/veljjanoski/formal-conjectures-proofs/blob/03e17cd05ef4d72abf00c889294efcfe9feb0d5f/FcProofs/Erdos935.lean) under its [MIT licence](Pell-LICENSE). The [problem page](https://www.erdosproblems.com/935) credits van Doorn and Aletheia for the Pell construction. [Consequences](Consequences.lean) contains the credited Left to Solve arguments used for (iii), the prime-by-prime inequality and supporting lemmas. Each source link pins a revision. The OpenAI modules retain their [licence](OPENAI-LICENSE).

## Reproduce

With Lean 4.34.1, Git, Bash and Python 3, run `bash bootstrap.sh` from this directory. The script downloads the pinned Mathlib checkout and cache, checks the hashes of all 507 bundled OpenAI files, builds the dependencies and checks the proofs. For a prepared checkout run `bash check935.sh`. The output for each of the three results should list only `propext`, `Classical.choice` and `Quot.sound`.

[Compare935](Compare935.lean) checks definitional equality of all three target types separately against [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/935.lean) on Lean 4.33.1. In that checkout, build `FormalConjectures.ErdosProblems.«935»` and run `lake env lean /absolute/path/to/Compare935.lean`. The standalone proofs do not import the reference declarations. This release records local verification. Left to Solve uses a different toolchain and restricts imports.

## Left to Solve

The [part (i) reduction](left-to-solve/Erdos935.erdos_935.parts.i.R3.lean) isolates the fixed-shift estimate and the polynomial construction. Its two inputs are proved in this standalone package. [Cover935.lean](left-to-solve/Cover935.lean) also checks the polynomial input directly against the same proposition on Lean 4.33.1 with the older Mathlib. Run it in the Formal Conjectures checkout with `lake env lean -DautoImplicit=false /absolute/path/to/Cover935.lean`. The [output](left-to-solve/Cover935.log) includes a style suggestion. Submitting a child proof separately requires the parent reduction to merge first.
