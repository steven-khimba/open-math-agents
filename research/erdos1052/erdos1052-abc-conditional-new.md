# abc and unitary perfect numbers: what follows, and where abc is silent

**Problem (Erdős 1052).** Are there finitely many unitary perfect numbers? A positive integer $n$ is *unitary perfect* (UPN) when $\sigma^*(n)=2n$, where $\sigma^*$ is multiplicative with $\sigma^*(p^e)=p^e+1$ (equivalently $\sigma^*(n)=\prod_{p^e\parallel n}(p^e+1)$). Five are known:
\[
6,\quad 60,\quad 90,\quad 87360,\quad 146361946186458562560000
\]
(OEIS A002827). Finiteness is open.

**Scope of this note.** We work out precisely what the abc conjecture would imply for unitary perfect numbers. We state abc exactly, collect the exact structure of a UPN, reduce every natural additive identity in that structure to one of a few atomic triples, apply abc to each, and record honestly whether a bound follows. The outcome is negative: **abc does not bound $v_2(n)$ or the number of prime factors, and we prove exactly why each attempted application is silent.** The few things that do follow from abc are one-sided radical lower bounds and an exponent bound for repeated components.

**Labels.** Two labels are used throughout.

- **[PROVED]** an unconditional theorem, with proof given or cited.
- **[CONJECTURAL]** a statement that follows from the abc conjecture. The implication "abc $\Rightarrow$ statement" is proved here; only abc itself is unproved.

Every lemma, proposition and table row carries one of these labels.

---

## 0. Verdict

| Question | Answer | Label |
|---|---|---|
| Does abc bound $a=v_2(n)$? | No bound is obtained. abc constrains only $\operatorname{rad}(2^a+1)$ from below; the inequality is compatible with every $a$. | [PROVED that the application gives no bound] |
| Does abc bound $\omega(n)$, the number of prime factors? | No bound is obtained. | [PROVED that the application gives no bound] |
| Does abc bound the exponents $e_p$ of repeated components? | Yes, conditionally: $p^{e-1-\varepsilon}\le K(\varepsilon)\,(2\operatorname{rad}(u))^{1+\varepsilon}\le K(\varepsilon)(2\delta)^{1+\varepsilon}$, where $u$ is the odd part of $p^e+1$ and $\delta=m/(2^a+1)$. This is not uniform. | [CONJECTURAL] |
| Is there a conditional finiteness theorem from abc alone? | No. The only finiteness theorem below is Proposition 5.5, which needs abc **plus** an unproved radical upper bound. | [PROVED as a conditional statement] |
| Are the five known UPNs compatible with abc on every associated triple? | Yes. Every associated abc quality is $<1$; the maximum is $0.947368$ (the seed triple of Wall's number). | [PROVED] |

The reason for the negative outcome is structural and is isolated in §6: by the Subbarao–Warren theorem, finiteness of UPNs is *equivalent* to a uniform bound on $\omega(n)$, while abc constrains a single additive equation $A+B=C$ and is blind to the number of multiplicative factors. All exact additive identities in the UPN structure collapse to the triples $(2^a,1,2^a+1)$ and $(2^a-1,2,2^a+1)$, whose radicals can saturate.

---

## 1. The abc conjecture, exactly

**Definition 1.1 (radical).** For $N\ge 1$, $\operatorname{rad}(N)=\prod_{p\mid N}p$, the product of the distinct prime divisors of $N$ (with $\operatorname{rad}(1)=1$).

**Conjecture 1.2 (abc; Oesterlé–Masser 1985).** *For every $\varepsilon>0$ there is a constant $K(\varepsilon)>0$ such that, for all coprime positive integers $A,B,C$ with $A+B=C$,*
\[
C\;\le\;K(\varepsilon)\,\operatorname{rad}(ABC)^{1+\varepsilon}. \tag{1.2}
\]

**Definition 1.3 (quality).** For a triple with $C>1$,
\[
q(A,B,C)=\frac{\log C}{\log \operatorname{rad}(ABC)}.
\]

**Remark 1.4 (equivalent forms).** [PROVED] Conjecture 1.2 is equivalent to each of the following:

1. For every $\varepsilon>0$, all but finitely many coprime triples satisfy $C\le\operatorname{rad}(ABC)^{1+\varepsilon}$.
2. $\limsup q(A,B,C)\le 1$, the supremum running over all coprime triples.
3. For every $\varepsilon>0$, $\max(|A|,|B|,|C|)\le K(\varepsilon)\operatorname{rad}(ABC)^{1+\varepsilon}$.

The equivalence of (1) with 1.2 is immediate (absorb the finitely many exceptions into $K(\varepsilon)$); (2) is a rewriting; (3) is the usual formulation for possibly signed integers, applied to $(|A|,|B|,|C|)$ ordered so that $C$ is the largest term.

The conjecture is not effective: no explicit $K(\varepsilon)$ is known. We use only the qualitative form and never a numerical value of $K$.

**Remark 1.5 (what abc can and cannot say).** [PROVED] abc is an *upper bound for $C$ in terms of the radical*. It never gives an upper bound for a radical, and it places no restriction on triples with $C\le\operatorname{rad}(ABC)^{1+\varepsilon}$. In particular, if $\operatorname{rad}(ABC)$ is of the same order as $C$, the conjecture is satisfied with room to spare and yields no information. This asymmetry is the source of every failure recorded below.

---

## 2. Exact structure of a unitary perfect number

Throughout, $n$ is unitary perfect and
\[
n=2^a m,\qquad m\ \text{odd},\qquad a=v_2(n).
\]

**Lemma 2.1 (evenness).** [PROVED] There is no odd UPN; hence $a\ge 1$ and $m\ge 3$.

*Proof.* Let $n$ be odd and UPN, with $k$ distinct prime factors. Each factor $p^e+1$ is even, so $2^k\mid\sigma^*(n)=2n$, whence $2^{k-1}\mid n$, impossible for odd $n$ when $k\ge 2$. If $k=1$ and $n=p^e$, then $p^e+1=2p^e$, i.e. $p^e=1$, impossible. $\square$

**Lemma 2.2 (seed divisibility and the delta decomposition).** [PROVED] We have
\[
2^a+1\mid m.
\]
Writing
\[
m=\delta\,(2^a+1),\qquad \delta=\frac{m}{2^a+1},
\]
the number $\delta$ is odd and
\[
\sigma^*(m)=2^{a+1}\delta. \tag{2.2}
\]

*Proof.* The defining equation is $(2^a+1)\sigma^*(m)=2^{a+1}m$. Since $\gcd(2^a+1,2^{a+1})=1$, we get $2^a+1\mid m$. Both $m$ and $2^a+1$ are odd, so $\delta$ is odd, and (2.2) follows after substituting $m=\delta(2^a+1)$. $\square$

**Lemma 2.3 (the gcd of the two global products).** [PROVED]
\[
\gcd\bigl(m,\sigma^*(m)\bigr)=\delta.
\]

*Proof.* $\gcd\bigl((2^a+1)\delta,\,2^{a+1}\delta\bigr)=\delta\gcd(2^a+1,2^{a+1})=\delta$. $\square$

**Lemma 2.4 (dyadic budget and odd-part product).** [PROVED] For $p^e\parallel m$ put
\[
t_p=v_2(p^e+1)\ge 1,\qquad u_p=\frac{p^e+1}{2^{t_p}}\ \text{(odd)}.
\]
Then
\[
\sum_{p^e\parallel m} t_p=a+1, \tag{2.4a}
\qquad
\prod_{p^e\parallel m} u_p=\delta, \tag{2.4b}
\qquad
k:=\omega(m)\le a+1. \tag{2.4c}
\]

*Proof.* Take $2$-adic valuations in (2.2): $\sum t_p=v_2(2^{a+1}\delta)=a+1$. Take odd parts: $\prod u_p=\delta$. Each $t_p\ge 1$, so $k\le\sum t_p=a+1$. $\square$

**Lemma 2.5 (product form).** [PROVED]
\[
\prod_{p^e\parallel n}\Bigl(1+\frac1{p^e}\Bigr)=2,
\qquad\text{equivalently}\qquad
\prod_{p^e\parallel m}\Bigl(1+\frac1{p^e}\Bigr)=\frac{2^{a+1}}{2^a+1}=2-\frac{2}{2^a+1}. \tag{2.5}
\]

*Proof.* $\sigma^*(n)/n=\prod(1+p^{-e})=2$; remove the factor $1+2^{-a}=(2^a+1)/2^a$. $\square$

**Lemma 2.6 (reciprocal form).** [PROVED]
\[
\prod_{p^e\parallel m}\Bigl(1-\frac1{p^e+1}\Bigr)=\frac{m}{\sigma^*(m)}=\frac{2^a+1}{2^{a+1}}=\frac12+\frac1{2^{a+1}}. \tag{2.6}
\]

*Proof.* $1-1/(p^e+1)=p^e/(p^e+1)$; multiply and use Lemmas 2.2–2.3. $\square$

**Lemma 2.7 (the exact near-equality).** [PROVED]
\[
m+(2^a-1)\delta=\sigma^*(m). \tag{2.7}
\]

*Proof.* $(2^a+1)\delta+(2^a-1)\delta=2^{a+1}\delta=\sigma^*(m)$. $\square$

**Lemma 2.8 (finiteness is exactly bounded width).** [PROVED, after Subbarao–Warren 1966] For every fixed $r$ there are finitely many UPNs with exactly $r$ distinct prime factors. Consequently
\[
\{\text{UPNs}\}\text{ is finite}\iff \sup_{n\ \mathrm{UPN}}\omega(n)<\infty.
\]

*Proof.* The forward implication is trivial. For the converse, suppose infinitely many distinct UPNs $n_j$ have exactly $r$ prime factors, and write $n_j=\prod_{i=1}^r q_{j,i}$ with the prime-power components ordered by increasing prime. Passing to a diagonal subsequence, each position $i$ is either eventually constant or tends to infinity. Let $C$ be the product of the constant positions and $D_j$ the product of the remaining ones. If $D_j=1$ infinitely often then $n_j=C$ infinitely often, contrary to distinctness; so $D_j>1$ on a tail. Since $\sigma^*(C)\sigma^*(D_j)=2CD_j$ and
\[
\frac{\sigma^*(D_j)}{D_j}=\prod_{q\parallel D_j}\Bigl(1+\frac1q\Bigr)\longrightarrow 1
\]
(all primes in $D_j$ tend to infinity), we get $\sigma^*(C)/C=2$. If $C=1$ this says $1=2$; otherwise $C$ is itself UPN, and then
\[
\frac{\sigma^*(CD_j)}{CD_j}=2\cdot\frac{\sigma^*(D_j)}{D_j}>2
\]
for $D_j>1$, contradicting $CD_j=n_j$ being UPN. $\square$

**Remark 2.9.** [PROVED] Lemma 2.8 reduces the problem to bounding the width $\omega(n)=k+1$ (the prime $2$ is always present, and $k=\omega(m)$). This is the sense in which "abc should bound the number of prime factors" would be enough. Section 6 shows that abc cannot supply it.

### 2.1 Exact data for the five known UPNs

Table 1 records the exact factorisations. Table 2 records the budget data of Lemma 2.4 and the exact identities, all recomputed with exact integer arithmetic.

**Table 1 (structure).** [PROVED by direct exact computation]

| $n$ | factorisation | $a$ | $m$ | $\delta$ | $k$ |
|---|---|---|---|---|---|
| $6$ | $2\cdot 3$ | $1$ | $3$ | $1$ | $1$ |
| $60$ | $2^2\cdot 3\cdot 5$ | $2$ | $15$ | $3$ | $2$ |
| $90$ | $2\cdot 3^2\cdot 5$ | $1$ | $45$ | $15$ | $2$ |
| $87360$ | $2^6\cdot 3\cdot 5\cdot 7\cdot 13$ | $6$ | $1365$ | $21$ | $4$ |
| $N_5$ | $2^{18}\cdot 3\cdot 5^4\cdot 7\cdot 11\cdot 13\cdot 19\cdot 37\cdot 79\cdot 109\cdot 157\cdot 313$ | $18$ | $558326515909036875$ | $2129838508875$ | $11$ |

Here $N_5=146361946186458562560000$, $m=N_5/2^a$, $\delta=m/(2^a+1)$, and $k=\omega(m)$ (number of odd prime-power components).

**Table 2 (budget).** [PROVED by direct exact computation]

| $n$ | $(t_p,u_p)$ for $p^e\parallel m$ | $\sum t_p$ | $a+1$ | $\prod u_p$ | $\delta$ | $\gcd(m,\sigma^*(m))$ |
|---|---|---|---|---|---|---|
| $6$ | $3:(2,1)$ | $2$ | $2$ | $1$ | $1$ | $1$ |
| $60$ | $3:(2,1)$, $5:(1,3)$ | $3$ | $3$ | $3$ | $3$ | $3$ |
| $90$ | $3:(1,5)$, $5:(1,3)$ | $2$ | $2$ | $15$ | $15$ | $15$ |
| $87360$ | $3:(2,1)$, $5:(1,3)$, $7:(3,1)$, $13:(1,7)$ | $7$ | $7$ | $21$ | $21$ | $21$ |
| $N_5$ | $3:(2,1)$, $5:(1,313)$, $7:(3,1)$, $11:(2,3)$, $13:(1,7)$, $19:(2,5)$, $37:(1,19)$, $79:(4,5)$, $109:(1,55)$, $157:(1,79)$, $313:(1,157)$ | $19$ | $19$ | $2129838508875$ | $2129838508875$ | $2129838508875$ |

In every row $\sigma^*(m)=2^{a+1}\delta$ holds exactly. Note that $2^a+1$ is *squarefree* in all five examples:
\[
3,\quad 5,\quad 3,\quad 65=5\cdot13,\quad 262145=5\cdot13\cdot37\cdot109.
\]

---

## 3. The atomic triples

**Definition 3.1.** For a UPN with the notation of §2, the *atomic triples* are
\[
\begin{aligned}
S_0(a)&=(2^a,\,1,\,2^a+1),\\
S_1(a)&=(2^a-1,\,2,\,2^a+1),\\
S_2(\delta)&=(1,\,\delta-1,\,\delta) \qquad(\delta\ge 3),\\
S_3(p,e)&=(p^e,\,1,\,p^e+1) \qquad(p\ \text{odd prime},\ e\ge 1).
\end{aligned}
\]

**Lemma 3.2 (all exact additive identities reduce to $S_0$ or $S_1$).** [PROVED] Let $n$ be a UPN.

1. $\delta\cdot 2^a+\delta=m$. Dividing by the common factor $\gcd(\delta 2^a,\delta)=\delta$ gives $S_0(a)$.
2. $m+(2^a-1)\delta=\sigma^*(m)$, and $\gcd\bigl(m,(2^a-1)\delta\bigr)=\delta$. Dividing by $\delta$ gives $S_1(a)$.
3. For every component, $p^e+1=p^e+1$ is $S_3(p,e)$.

*Proof.* (1) is $m=\delta(2^a+1)$. (2) is Lemma 2.7; the gcd is $\delta\gcd(2^a+1,2^a-1)=\delta$, because $\gcd(2^a+1,2^a-1)\mid 2$ and both numbers are odd. (3) is the definition of a component successor. $\square$

**Remark 3.3.** [PROVED] There is no other exact additive identity among the elementary blocks $2,\ 2^a+1,\ \delta,\ m,\ \sigma^*(m),\ p^e,\ p^e+1$ except those obtained by multiplying a triple by a common factor: the multiplicative relations are $m=\delta(2^a+1)$ and $\sigma^*(m)=\delta\,2^{a+1}$, and the only additive relation between the blocks is their linear combination (2.7). Any split of a product into a sum of two coprime parts must use these; the primitive parts are $S_0$ and $S_1$. (This is an observation about the identities available, not a claim about all conceivable number-theoretic arguments.)

---

## 4. Applying abc: attempt by attempt

In each subsection we form the triple, compute its radical, write down what abc gives, and decide whether it bounds anything. Table 3 at the end summarises.

### 4.1 The seed triple $S_0(a)=(2^a,1,2^a+1)$

**Radical.** [PROVED] $\operatorname{rad}(2^a\cdot 1\cdot(2^a+1))=2\operatorname{rad}(2^a+1)$.

**What abc gives.** [CONJECTURAL] For every $\varepsilon>0$,
\[
2^a+1\le K(\varepsilon)\bigl(2\operatorname{rad}(2^a+1)\bigr)^{1+\varepsilon},
\]
hence, since $2^a+1>2^a$,
\[
\operatorname{rad}(2^a+1)\;\ge\; c(\varepsilon)\,2^{\,a/(1+\varepsilon)}. \tag{4.1}
\]

**Verdict.** [PROVED] (4.1) does **not** bound $a$: it is a lower bound for the radical, and $\operatorname{rad}(2^a+1)\le 2^a+1$ is compatible with it for every $a$.

**Exact quality.** Put $C=2^a+1$, $L=\log C$, $P\!P=C/\operatorname{rad}(C)$. Then
\[
q_0(a)=\frac{L}{\log 2+\log\operatorname{rad} C}=\frac{L}{L+\log 2-\log P\!P}. \tag{4.2}
\]
[PROVED] Hence $q_0(a)\le 1$ iff $P\!P(2^a+1)\le 2$. Numerically:
\[
q_0(1)=0.613147,\quad q_0(2)=0.698970,\quad q_0(3)=1.226294,\quad q_0(6)=0.857598,\quad q_0(9)=1.317571,\quad q_0(18)=0.947368.
\]
For the five known UPNs, $2^a+1$ is squarefree, so $q_0<1$ in every case. Values with $q_0>1$ exist ($a=3,9,15,27,\dots$): they are the finitely many exceptions that abc permits for each $\varepsilon$; for $a=3^j$ one has $P\!P\ge 3^j$ and $q_0\ge L/(L+\log 2-j\log 3)\to 1$. None of this excludes any $a$.

**Obstruction.** abc gives no upper bound for a radical, and $2^a+1$ can be squarefree, in which case (4.1) is weaker than the triviality $\operatorname{rad}(2^a+1)=2^a+1$.

### 4.2 The middle triple $S_1(a)=(2^a-1,2,2^a+1)$

**Radical.** [PROVED] $2\operatorname{rad}(2^a-1)\operatorname{rad}(2^a+1)$ (with $\operatorname{rad}(2^a-1)=1$ for $a=1$).

**What abc gives.** [CONJECTURAL] For every $\varepsilon>0$,
\[
2^{a+1}\le K(\varepsilon)\bigl(2\operatorname{rad}(2^a-1)\operatorname{rad}(2^a+1)\bigr)^{1+\varepsilon},
\]
i.e.
\[
\operatorname{rad}(2^a-1)\operatorname{rad}(2^a+1)\;\ge\;c(\varepsilon)\,2^{\,a(1-\varepsilon)}. \tag{4.3}
\]

**Verdict.** [PROVED] (4.3) does **not** bound $a$: since $\operatorname{rad}(2^a+1)\le 2^a+1$, it is implied by $\operatorname{rad}(2^a-1)\ge c\,2^{-\varepsilon a}$, which holds trivially with $\operatorname{rad}(2^a-1)\ge 1$.

**Quality.** With $C=2^a+1$,
\[
q_1(a)=\frac{\log C}{\log 2+\log\operatorname{rad}(2^a-1)+\log\operatorname{rad}(2^a+1)}\le q_0(a). \tag{4.4}
\]
[PROVED] For the five known UPNs:
\[
q_1(6)=0.613147,\ q_1(60)=0.473197,\ q_1(90)=0.613147,\ q_1(87360)=0.527598,\ q_1(N_5)=0.532071,
\]
all far below $1$.

**Obstruction.** To exclude a given $a$ one would need $q_1(a)>1+\varepsilon$. Since $q_1\le q_0$ and $q_0\le 1$ whenever $2^a+1$ is squarefree, abc excludes only the sparse set of $a$ for which $2^a\pm1$ are both extremely powerful. A family of UPNs with squarefree seeds would be untouched.

### 4.3 Component triples $S_3(p,e)=(p^e,1,p^e+1)$, $p^e\parallel m$

**Radical.** [PROVED] $p\operatorname{rad}(p^e+1)=2p\operatorname{rad}(u_p)$, where $u_p=(p^e+1)/2^{t_p}$ is odd and $u_p\mid\delta$ (Lemma 2.4).

**What abc gives.** [CONJECTURAL] For every $\varepsilon>0$,
\[
p^e+1\le K(\varepsilon)\bigl(2p\operatorname{rad}(u_p)\bigr)^{1+\varepsilon},
\]
hence, using $p^e<p^e+1$,
\[
p^{\,e-1-\varepsilon}\;\le\; K(\varepsilon)\bigl(2\operatorname{rad}(u_p)\bigr)^{1+\varepsilon}
\;\le\;K(\varepsilon)(2\delta)^{1+\varepsilon}. \tag{4.5}
\]

**Verdict.** [PROVED] (4.5) does **not** bound $k$ or $a$, for two separate reasons.

1. *Simple components ($e=1$) are invisible.* For $e=1$,
\[
q_3(p,1)=\frac{\log(p+1)}{\log p+\log\operatorname{rad}(p+1)}\le\frac{\log(p+1)}{\log(2p)}\le 1, \tag{4.6}
\]
because $\operatorname{rad}(p+1)\ge 2$ and $2p\ge p+1$. Equality would require $p=1$. So abc is never violated by a simple component, however large $p$ is. For Mersenne terminals $p=2^t-1$ the quality is $t\log2/\log(2(2^t-1))\to 1$ but stays below $1$: e.g. $q_3(3,1)=0.773706$, $q_3(7,1)=0.787949$, $q_3(31,1)=0.839744$, $q_3(127,1)=0.876239$, $q_3(8191,1)=0.928583$.
2. *Repeated components are bounded only through $\delta$.* For $e\ge 2$ and $\varepsilon<1$, (4.5) gives
\[
p\le C(\varepsilon)\,\delta^{(1+\varepsilon)/(1-\varepsilon)}. \tag{4.7}
\]
This bounds $p$ in terms of $\delta$, not $\delta$ in terms of anything. Since $\delta$ is unbounded (it is $2.1\cdot10^{12}$ for $N_5$), (4.7) yields no uniform bound.

**The constraint really can bite on a repeated component.** The triple $(239^2,1,239^2+1)$ with $239^2+1=57122=2\cdot13^4$ has radical $2\cdot13\cdot239=6214$ and quality
\[
q_3(239,2)=\frac{\log 57122}{\log 6214}=1.253978>1.
\]
[PROVED] Other examples: $q_3(7,2)=0.920802$ ($7^2+1=2\cdot5^2$), $q_3(41,2)=0.955457$ ($41^2+1=2\cdot29^2$), $q_3(125,3)=0.904467$. None of these prime powers occurs in a known UPN (the prime $7$ does occur in $87360$, but only with exponent $1$). For the five known UPNs the largest component quality is $0.800040$ (the component $5^4$ of $N_5$, with $5^4+1=626=2\cdot313$).

**Obstruction.** The radical $\operatorname{rad}(p^e+1)$ is typically comparable to $p^e$ itself. abc constrains a component only when $p^e+1$ is accidentally very powerful, i.e. when $u_p$ is small. Since $u_p\mid\delta$ and $\delta$ is a product of many such $u$'s, the hardest configurations are exactly those with many components, where each $u_p$ can be large and abc is weakest.

### 4.4 The delta triple $S_2(\delta)=(1,\delta-1,\delta)$

**Radical.** [PROVED] $\operatorname{rad}(\delta)\operatorname{rad}(\delta-1)$.

**What abc gives.** [CONJECTURAL] For $\delta\ge 3$ and every $\varepsilon>0$,
\[
\delta\le K(\varepsilon)\bigl(\operatorname{rad}(\delta)\operatorname{rad}(\delta-1)\bigr)^{1+\varepsilon}. \tag{4.8}
\]

**Verdict.** [PROVED] No bound: $\operatorname{rad}(\delta-1)\le\delta-1$, so (4.8) is implied by $\operatorname{rad}(\delta)\ge 1$. The quality
\[
\frac{\log\delta}{\log\operatorname{rad}(\delta)+\log\operatorname{rad}(\delta-1)}
\]
equals $0.613147,\ 0.506451,\ 0.569377,\ 0.530052$ for $60,90,87360,N_5$ respectively (all below $1$). It can exceed $1$ (e.g. $\delta=9$: quality $\log9/\log6=1.226294$), and abc permits only finitely many such $\delta$ for each $\varepsilon$; but $\delta$ is an output of the problem, not an input one can choose, so no UPN is excluded.

### 4.5 Multiplying all component inequalities

Multiplying (4.5) over all $p^e\parallel m$ and using $\prod u_p=\delta$:
\[
m=\prod p^e\le K^k2^{k(1+\varepsilon)}\,\operatorname{rad}(m)^{1+\varepsilon}\Bigl(\prod\operatorname{rad}(u_p)\Bigr)^{1+\varepsilon}
\le K^k2^{k(1+\varepsilon)}m^{1+\varepsilon}\delta^{1+\varepsilon},
\]
where $\prod\operatorname{rad}(u_p)\le\prod u_p=\delta$ was used, together with $\operatorname{rad}(m)\le m$.

**Verdict.** [PROVED] The resulting inequality is the tautology
\[
1\le K^k2^{k(1+\varepsilon)}m^{\varepsilon}\delta^{1+\varepsilon},
\]
so the multiplication carries **no** information. This is typical: any product of abc inequalities loses one factor of each term to the radical estimate and ends up weaker than triviality.

### 4.6 Splitting the global products

**The split $(m,\sigma^*(m)-m,\sigma^*(m))$.** [PROVED] By Lemmas 2.3 and 2.7, the gcd is $\delta$ and the primitive triple is exactly $S_1(a)$. No new information.

**The split $(\delta 2^a,\delta,m)$.** [PROVED] The gcd is $\delta$ and the primitive triple is $S_0(a)$. No new information.

**The split through $\sigma^*(m)=\prod(p^e+1)$.** [PROVED] Any partition of the components into two groups $X,Y$ gives $\sigma^*(X)\sigma^*(Y)=2XY$, an exact *multiplicative* identity. To turn it into an additive one, compare the two sides: $\sigma^*(X)\sigma^*(Y)-2XY=0$. The defect is zero, so there is no abc triple with a small nonzero defect to exploit: the only way to get one is to split a factor, which returns $S_0$ or $S_1$.

**The trivial split $(n,n,2n)$.** [PROVED] Dividing by $\gcd=n$ gives $(1,1,2)$, whose radical is $2$ and whose quality is $1$. No information.

### 4.7 Summary of the attempts

**Table 3.** [PROVED for the obstruction column; CONJECTURAL for the abc consequence column]

| # | Triple | abc consequence | Bounds $a$ or $k$? | Exact obstruction |
|---|---|---|---|---|
| 1 | $(2^a,1,2^a+1)$ | $\operatorname{rad}(2^a+1)\ge c\,2^{a/(1+\varepsilon)}$ | No | radical lower bound; $2^a+1$ can be squarefree |
| 2 | $(2^a-1,2,2^a+1)$ | $\operatorname{rad}(2^a-1)\operatorname{rad}(2^a+1)\ge c\,2^{a(1-\varepsilon)}$ | No | implied by $\operatorname{rad}(2^a-1)\ge1$ |
| 3 | $(p^e,1,p^e+1)$ | $p^{e-1-\varepsilon}\le K(2\operatorname{rad}u)^{1+\varepsilon}$ | No for $k$; bounds $e$ only when $u$ small | $e=1$ gives quality $\le1$ always |
| 4 | $(1,\delta-1,\delta)$ | $\delta\le K(\operatorname{rad}\delta\operatorname{rad}(\delta-1))^{1+\varepsilon}$ | No | $\operatorname{rad}(\delta-1)\le\delta-1$ |
| 5 | product of 3 | $1\le K^k2^{k(1+\varepsilon)}m^\varepsilon\delta^{1+\varepsilon}$ | No | tautology |
| 6 | $(\delta 2^a,\delta,m)$ | same as 1 | No | reduces to 1 |
| 7 | $(m,(2^a-1)\delta,\sigma^*(m))$ | same as 2 | No | reduces to 2 |
| 8 | $(n,n,2n)$ | $(1,1,2)$ | No | trivial |

---

## 5. What abc does give

We collect the conditional consequences. None of them is a finiteness statement.

**Proposition 5.1 (seed radical).** [CONJECTURAL] For every $\varepsilon>0$ there is $c(\varepsilon)>0$ such that every UPN satisfies
\[
\operatorname{rad}(2^a+1)\ge c(\varepsilon)\,2^{a/(1+\varepsilon)}.
\]

**Proposition 5.2 (paired radical).** [CONJECTURAL] For every $\varepsilon>0$ there is $c(\varepsilon)>0$ such that every UPN satisfies
\[
\operatorname{rad}(2^a-1)\operatorname{rad}(2^a+1)\ge c(\varepsilon)\,2^{a(1-\varepsilon)}.
\]

**Proposition 5.3 (repeated components).** [CONJECTURAL] For every $0<\varepsilon<1$ there is $C(\varepsilon)$ such that every repeated component $p^e\parallel n$ ($e\ge2$) satisfies
\[
p^{\,e-1-\varepsilon}\le C(\varepsilon)\bigl(2\operatorname{rad}(u_p)\bigr)^{1+\varepsilon},
\qquad\text{hence}\qquad
p\le C(\varepsilon)\,\delta^{(1+\varepsilon)/(1-\varepsilon)}.
\]
In particular, a repeated component with bounded odd part $u_p$ is bounded.

**Proposition 5.4 (delta).** [CONJECTURAL] For every $\varepsilon>0$ there is $K(\varepsilon)$ such that every UPN with $\delta\ge3$ satisfies
\[
\delta\le K(\varepsilon)\bigl(\operatorname{rad}(\delta)\operatorname{rad}(\delta-1)\bigr)^{1+\varepsilon}.
\]

**Proposition 5.5 (abc plus a supplementary radical bound implies finiteness).** [PROVED as a conditional statement] Assume abc. If there are $\varepsilon\in(0,\tfrac12)$ and $B>0$ such that
\[
\operatorname{rad}(2^a-1)\operatorname{rad}(2^a+1)\le B\,2^{\varepsilon a}
\]
for every UPN, then there are finitely many UPNs.

*Proof.* Proposition 5.2 with exponent $\varepsilon'=1/2-\varepsilon$ gives
\[
c\,2^{a(1/2+\varepsilon)}\le \operatorname{rad}(2^a-1)\operatorname{rad}(2^a+1)\le B\,2^{\varepsilon a},
\]
so $c\,2^{a/2}\le B$, i.e. $a\le 2\log_2(B/c)$, and finiteness follows from Subbarao–Warren's fixed-$2$-component theorem (finitely many UPNs for each fixed $a$). $\square$

The supplementary hypothesis of Proposition 5.5 is *not* a consequence of abc and is not known; abc only gives lower bounds for radicals. It is stated to make precise what extra input would close the problem.

**Boxed summary.**
> [PROVED] No finiteness of UPNs follows from abc in the applications of this note.
> [CONJECTURAL] The only abc consequences are the radical lower bounds 5.1, 5.2, 5.4 and the exponent bound 5.3.
> [PROVED] Finiteness is equivalent to a uniform bound on $\omega(n)$ (Lemma 2.8); the analysis of §4 shows that abc supplies no such bound.

---

## 6. Why abc cannot bound the width

**Equivalence.** By Lemma 2.8, UPNs are finite iff $\omega(n)$ is bounded. The unconditional theorems in this direction (Subbarao–Warren's fixed-width finiteness and fixed-$2$-component finiteness, Wall's lower bound of nine odd components for any new example, Graham's classification for squarefree odd part) are either finiteness at a fixed width or a *lower* bound on the width. None gives an upper bound, and the uniform gap is exactly the width.

**abc is a one-equation statement.** Conjecture 1.2 constrains a single coprime triple $A+B=C$. A UPN is a solution of a *multiplicative* equation in $k+1$ factors,
\[
\prod_{i=0}^{k}\Bigl(1+\frac1{q_i}\Bigr)=2,\qquad q_0=2^a,
\]
which is one equation in the $k+1$ rational unknowns $q_0,\dots,q_k$. The width $k+1$ is the number of unknowns, not the size of a term in an additive equation. abc has no formulation that counts unknowns.

**Every atomic triple is either abc-trivial or accidental.** [PROVED] The exact statements are:

- simple components: $q\le1$ always (4.6);
- the seed and middle triples: $q\le1$ whenever $2^a+1$ is squarefree, which holds for all five known UPNs (Table 1);
- Mersenne terminals: $q\to 1$ from below;
- repeated components and $\delta$: $q>1$ requires an accidental powerful part, which is precisely what abc would limit.

More precisely [PROVED]: if $2^a+1$ is squarefree, every $u_p$ is squarefree, and $\delta-1$ is squarefree, then every atomic triple has quality $\le1$ and the abc inequality holds with $K=1$. To exclude such a UPN one would need a *new* statement, not abc.

**The radical can saturate.** [PROVED] For each atomic triple there is no structural reason for the radical to be small: $2^a+1$ can be squarefree; $p+1$ can be a power of $2$ (then $\operatorname{rad}(p+1)=2$); the odd part $u_p$ of $p^e+1$ can be squarefree (then $\operatorname{rad}(p^e+1)=2u_p$); and $\delta-1$ can be prime. In each case the abc inequality is weaker than, or as weak as, the trivial inequality $C\le C$ up to a bounded factor.

**What a successful conditional proof would need.** One of the following, none of which abc supplies:

1. a uniform upper bound for $\omega(n)$;
2. an upper bound $\operatorname{rad}(2^a\pm1)\le 2^{\varepsilon a}B$ (Proposition 5.5);
3. a theorem forcing the powerful parts $(p^e+1)/\operatorname{rad}(p^e+1)$ to be unbounded in a way that conflicts with $\prod u_p=\delta$ and $\sum t_p=a+1$.

---

## 7. Honest verdict

- **What is proved unconditionally:** the structural lemmas of §2 (including the exact identities and the equivalence "finiteness $\iff$ bounded width"), and the no-go observations of §6 (simple components always have abc quality $\le1$; the seed/middle triples have quality $\le1$ whenever $2^a+1$ is squarefree, as in all five known examples; every attempted application yields only radical lower bounds).
- **What is proved under abc:** Propositions 5.1–5.4: radical lower bounds and the exponent bound $p^{e-1-\varepsilon}\le K(2\operatorname{rad}u_p)^{1+\varepsilon}$ for repeated components. Proposition 5.5 gives finiteness only after adding an unproved radical upper bound.
- **What is heuristic only:** any claim that abc "should" make unitary perfect numbers finite. The five known examples have every associated abc quality below $0.95$, and the repeated-component bound (4.5) only bites when a successor is accidentally powerful. We found no route by which abc excludes an infinite family of UPNs, and the equivalence of Lemma 2.8 indicates why: the needed uniformity is a bound on the number of factors, which is invisible to a one-equation inequality.

All numerical statements in this note were checked with exact integer arithmetic (SymPy factorisation; no floating point in any equality test; logarithms used only to display qualities).
