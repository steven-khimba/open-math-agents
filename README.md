# Weak Hall in Lean

**Steven Kearney** · [@steven-khimba](https://github.com/steven-khimba) · 12 December 2026 · [Cite this software](CITATION.cff)

How close can a square come to a cube without equalling it? For every real $\varepsilon>0$, there is a constant $C_\varepsilon>0$ such that all integers $x,y$ with $y^2\ne x^3$ satisfy

$$
|y^2-x^3| > C_\varepsilon |x|^{1/2-\varepsilon}.
$$

[Hall.weak_hall_conjecture](WeakHall.lean) proves this bound. The constant may depend on $\varepsilon$. The original Hall conjecture would require the exact exponent $1/2$, which remains outside this result.

[Hall.eventual_gap](WeakHall.lean) gives a useful consequence. For **any** fixed factor $A$, the same inequality with $A$ in place of $C_\varepsilon$ holds once $|x|$ is sufficiently large, simultaneously for every eligible $y$. Apply weak Hall with $\varepsilon/2$ and let $|x|^{\varepsilon/2}$ absorb the factor. The threshold may depend on both $A$ and $\varepsilon$.

## How the proof works

Write $k=y^2-x^3$. The large-gap case $|k|\ge |x|^3$ follows from integrality and a choice of constant below one. Otherwise $x>0$ and $y^2<2x^3$. Divide the three numbers $x^3,y^2,|k|$ by $g=\gcd(x^3,y^2)$ and order the resulting terms as a coprime triple $a+b=c$. The [coprime-triple argument](HallReduction.lean) gives

$$
x^3\le gc,\qquad g\,\mathrm{rad}(abc)\le x|y||k|.
$$

Here $\mathrm{rad}$ multiplies the distinct prime factors. Apply the [proved constant form of abc](OAI/NumberTheory/ABC/Main.lean) with $q=1+\min(\varepsilon,1)/3$. This yields $x^6<K^2(2x^5k^2)^q$. A gap at most $C_\varepsilon x^{1/2-\varepsilon}$ would make the right-hand side smaller than $x^6$, since $(6-2\varepsilon)q\le6$ and we may choose $C_\varepsilon=1/(2(|K|+1))$.

## Verification

The standalone proof uses Lean 4.34.1. The [axiom audit](verification/proof.log) checks the imported abc theorem, weak Hall and the corollary. Each uses only `propext`, `Classical.choice` and `Quot.sound`. The proof imports no open conjecture or unproved abc assumption.

With Git, Python 3, Bash and Lean via elan, run from this directory on Linux or macOS with network access and room for Mathlib and its cache.

```sh
bash verify.sh
```

This checks the bundled files, obtains [pinned Mathlib](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612), builds the proof and checks the axiom lists. Use `bash verify.sh --cached` when the pinned dependencies and Mathlib cache are already installed. To repeat the [source comparison](verification/sources.log) against GitHub, run `python3 verify_sources.py --upstream` with an authenticated GitHub CLI.

### Reference statement

The [separate comparison](verification/statement.log) uses Lean 4.33.1. [compare.py](compare.py) checks that the definitions and signature in [Compare.lean](Compare.lean) correspond to the shipped proof. Lean then checks definitional equality with the [Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Hall.lean) by reflexivity. Only the type of the reference theorem is read. No proof object crosses Lean versions.

```sh
git clone https://github.com/google-deepmind/formal-conjectures.git .build/reference
git -C .build/reference checkout --detach 9097e2f90e66d2f6244209cb1c07f7120d17ec53
bash compare.sh "$PWD/.build/reference"
```

## Authorship and sources

Steven Kearney, assisted by OpenAI Codex, assembled the standalone proof, formalised the uniform large-input corollary and prepared the verification scripts and release. This builds on the [earlier five-result package](https://github.com/steven-khimba/open-math-agents/releases/tag/abc-five-v1.0.0).

- [@tox5tox5](https://github.com/tox5tox5) wrote the [Lean reduction from abc](https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Hall.weak_hall_conjecture.R2.lean) and [coprime-triple proof](https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Hall.weak_hall_conjecture.R2.H2.lean) for Left to Solve.
- [OpenAI](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean) supplied the formal abc proof. The project includes its 507 required source files.
- The Formal Conjectures authors supplied the reference definitions and statement.

This is an independent software release. It makes no claim of mathematical priority or of acceptance by Left to Solve. See [NOTICE](NOTICE) and [LICENSE](LICENSE).
