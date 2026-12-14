# Radicals, gaps and consecutive products

**Steven Kearney · 12 December 2026 · Revised 14 December 2026**

[Main paper · 8 pages](Radicals.pdf) · [Further applications · 4 pages](FurtherApplications.pdf) · [Lean evidence](evidence/README.md) · [Verification log](evidence/replay.log)

For distinct positive integers $u,v$ and $0<\eta<1$, the constant form of $abc$ gives

$$
\max(u,v)^{1-\eta} \ll_\eta |u-v|\,\operatorname{rad}(uv).
$$

The choice of the two integers changes from one problem to the next. A square and a cube give weak Hall. Two values of a polynomial a fixed distance apart control a whole block of consecutive integers. For a factorisation of $n!$, we take the two factors with smallest radicals.

## [Main paper](Radicals.pdf)

- **Pages 1–2.** The gap inequality, weak Hall and the four cases of [Erdős 936](https://www.erdosproblems.com/936).
- **Pages 3–4.** Theorem 4 covers all three parts of [935](https://www.erdosproblems.com/935) and the upper bound in [367](https://www.erdosproblems.com/367). A polynomial with at most two critical values explains why the upper exponent is two. An exact periodic factor relates the powerful part of a product to the product of the powerful parts. One Pell sequence then gives both lower bounds.
- **Page 5.** A fixed five-term identity gives $\gg L/\log L$ primes of exponent one in every sufficiently long block of length $L$. [Venkat](https://hexagonmath.org/2611.00598v1) obtains the exact eventual minimum under $abc$. The existence of a powerful block of length at least three in [137](https://www.erdosproblems.com/137) remains a separate question.
- **Page 6.** A single valuation bound on the omitted factors gives $n-f(n)\le(1+o(1))\log_2 n$ for the minimum width in [393](https://www.erdosproblems.com/393). See also the [Tao and Turturean discussion](https://www.erdosproblems.com/forum/thread/393).
- **Pages 7–8.** Formal scope, credits and references, including [Hughes’s stronger lower bound for 367](https://github.com/scottdhughes/erdos367/tree/6666c2f1bf7be45a2b91e70a24b1f1a2ab8b672b) and [Prizmic’s overlapping Lean results](https://zenodo.org/records/25134529).

## [Further applications of the radical gap inequality](FurtherApplications.pdf)

The separate note treats finiteness questions for 366 and 398, large prime factors of exponent one for 977, and primes shared by disjoint blocks in 931 and 930. Two disjoint blocks with powerful combined product and greater length $L$ must span at least $L^{47/34-o(1)}$ integers as $L$ grows. The note explains where this exponent comes from and why unrestricted gaps remain an obstacle.

## What has been checked

[UniformGap.lean](UniformGap.lean) proves the common gap estimate in powered form and checks the five-term polynomial identity over the integers. [Distance.lean](Distance.lean) proves the pointwise distance bound for $0<\varepsilon<1/2$ under $\operatorname{rad}(x)\le x^{\varepsilon/2}$ and $\operatorname{rad}(y)^2\le y$. Both use [OpenAI’s Lean development of abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean).

The [six proof archives](evidence/README.md) identify each formal target. In particular, the Lean proof of 935 tracks divisibility throughout the polynomial induction. The paper gives a critical-value argument. The exact periodic correction, logarithmic Pell bound, fixed-shift estimate, quantitative count for 137, logarithmic width bound for 393 and the further applications are paper arguments. The arithmetic tests check finite examples and identities.

## Reproduction

Run these commands from this directory.

- `bash verify.sh --quick` checks the archive digests, recorded results and exact examples offline with Python 3.9 or later.
- `bash verify.sh` uses the pinned 393 archive to prepare the common Lean environment, then checks the two companion files against their recorded axiom reports. A first build needs elan, Git, Python 3, network access and enough space for Mathlib. The individual archive READMEs describe full builds for the six original projects.
- `bash verify.sh --prepared` reuses Lean 4.34.1 and a prepared `LEAN_PATH` with the pinned OpenAI and Mathlib modules.
- `tectonic Radicals.tex` and `tectonic FurtherApplications.tex` rebuild the [main manuscript](Radicals.tex) and [separate note](FurtherApplications.tex).

The original proof packages retain their licences and contributor notices. Steven Kearney used OpenAI Codex to develop the arguments, check the formal proofs and prepare both manuscripts.
