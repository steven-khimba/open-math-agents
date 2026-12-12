# How close can the factors of a factorial be?

**Steven Kearney, with OpenAI Codex · 12 December 2026**

[Paper](Erdos393.pdf) · [Lean proof](Erdos393.lean) · [Axiom report](Audit.log) · [Erdős problem 393](https://www.erdosproblems.com/393)

Let $f(n)$ be the minimum width of a set of at least two distinct positive integers with product $n!$. Width means largest minus smallest. The [Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/393.lean) asks whether $f(n)$ tends to infinity.

**Lean result.** The theorem `Erdos393.erdos_393` proves that it does. The corollary `Erdos393.finite_width_one` gives a negative answer to the question of infinitely many factorials of width one. The [audit](Audit.log) includes the imported abc theorem. Only propext, Classical.choice and Quot.sound occur.

**Paper result.** For every $ε>0$, the paper gives $n-f(n)=O_ε(n^{1/2+ε})$, so $f(n)/n$ tends to one. This quantitative argument is separate from the formal proof. It bounds the product of the radicals of all factors by splitting the primes at the mean block size in a balanced multinomial coefficient. Pairing adjacent factors then gives a lower bound on their number. Counting powers of two converts this into a lower bound on the width.

## The endpoint proof

Write the extreme factors as $a$ and $a+m$. Divide $a+m=a_t$ by the gcd of $a$ and $m$. Both endpoints divide $n!$ and the gap is at most $n$ for a minimiser. Thus every prime in the reduced triple is at most $n$. Applying abc with exponent two and using the primorial bound gives $a+m≤Cm16^n$. If $m≤B$, then $n!≤(BC16^n)^{B+1}$. This contradicts factorial growth for each fixed positive $B$.

## Reproduction

Run `bash verify.sh` with elan, Git, Python 3 and network access. The project pins Lean 4.34.1 and Mathlib at d13f23b723b8a846827a245b89c10fc7d3f11612. The script checks source hashes, fetches dependencies, builds the target and audits the declarations. Use `python3 verify_sources.py --upstream` with an authenticated GitHub CLI to compare all 507 bundled files with the original Git objects.

The [reference check](Compare393.lean) is separate. In a checkout of Formal Conjectures at 9097e2f90e66d2f6244209cb1c07f7120d17ec53 with Lean 4.33.1, run `lake build FormalConjectures.ErdosProblems.«393»` then `lake env lean /absolute/path/to/Compare393.lean`. It reads only the reference types and checks definitional equality by reflexivity. The second comparison checks the original infinitude question. The standalone proof establishes finiteness of that same set. No proof object crosses Lean versions. See [verification](verification.txt).

## Credits and scope

Florian Luca (2002) proved a more general polynomial implication from abc. [Daniel Veljjanoski](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-02-000011) formalised the conditional result for this problem. This project uses a direct argument on the endpoints and imports [OpenAI’s Lean proof of abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean). See the [discussion](https://www.erdosproblems.com/forum/thread/393) for related arguments by Terence Tao and David Turturean, including a stronger proposed logarithmic error bound. No priority or platform acceptance is claimed. [Credits and licences](NOTICE).
