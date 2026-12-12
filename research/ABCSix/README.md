# Radicals, gaps and consecutive products

**Steven Kearney · 12 December 2026**

[Read the paper](Radicals.pdf) · [LaTeX source](Radicals.tex) · [Lean evidence](evidence/README.md) · [Final-file checks](evidence/replay.log)

One inequality links the six problems. For distinct positive integers $u,v$ and $0<\eta<1$,

$$
\max(u,v)^{1-\eta} \ll_\eta |u-v|\,\operatorname{rad}(uv).
$$

The proofs use the constant form of $abc$. The formal input is [OpenAI's Lean theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean).

1. **Radicals and separation, pp. 1–2.** Taking the larger of the square and cube as the height yields weak Hall directly. The same estimate bounds the distance from a large integer with a small radical to every distinct powerful number, giving the four cases of Erdős 936.
2. **Consecutive products, pp. 3–5.** The critical values of a polynomial control the radical of a fixed block. An exact periodic correction links Erdős 935 and 367, so a single Pell sequence gives both lower bounds. The five-term identity then yields at least a constant times $L/\log L$ primes of exponent one in every sufficiently long block of length $L$, uniformly in the starting point.
3. **Factorial width, p. 6.** Choosing the two factors with smallest radicals and counting even factors gives $n-f(n)\le(1+o(1))\log_2 n$ using only exponent two in $abc$.

Page 7 identifies the formal results and credits. Page 8 gives the references, including [Venkat's sharper minimum for 137](https://hexagonmath.org/pdf/2611.00598v1) and the [Tao and Turturean discussion of 393](https://www.erdosproblems.com/forum/thread/393).

## What has been checked

[UniformGap.lean](UniformGap.lean) proves the common gap inequality in powered form and checks the five-term polynomial identity over the integers. [Distance.lean](Distance.lean) proves the two-sided pointwise distance bound for $0<\varepsilon<1/2$ under $\operatorname{rad}(x)\le x^{\varepsilon/2}$ and $\operatorname{rad}(y)^2\le y$. The sequence version follows on paper by applying those bounds eventually.

The six [archived projects](evidence/README.md) cover the original targets. Their final modules were rechecked with cached dependencies.

The critical-value construction, exact correction, logarithmic Pell lower bound, estimate for the powerful part at fixed shifts, quantitative count for 137 and logarithmic width bound for 393 are paper arguments. The existence of even one powerful block of length at least three remains open.

## Reproduction

Run these commands from this directory.

- `bash verify.sh --quick` checks the evidence and exact arithmetic examples offline with Python 3.9 or later.
- `bash verify.sh` uses the pinned 393 archive to prepare the common Lean environment, then checks the two companion files against their recorded axiom reports. A first build needs elan, Git, Python 3, network access and enough space for Mathlib. The individual archive READMEs describe full builds for the six original projects.
- `bash verify.sh --prepared` reuses Lean 4.34.1 and a prepared `LEAN_PATH` with the pinned OpenAI and Mathlib modules. This was the mode used for the companion checks.
- `tectonic Radicals.tex` rebuilds the manuscript.

The original proof packages retain their licences and contributor notices. Steven Kearney used OpenAI Codex to develop the arguments, check the formal proofs and prepare the manuscript.
