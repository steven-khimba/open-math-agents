# The low core terminals when the 5-exponent has two-valuation 2

Take repeated prime \(5\), exponent \(e=4m\) with \(m\) odd, and binary height \(v_2(a)\ge2\). The binary packet owns ordinary \(3\): the repeated prime 5 does not divide its seed at these heights, and that seed is \(2\bmod3\). Consequently every ordinary core label is \(1\bmod3\). This discussion concerns the core seed \((5^{4m}+1)/2\) and permits arbitrary ordinary width and depth.

## Restricting the odd multiplier

The core always inherits terminal \(313\) and the path \(313\to157\to79\) because \(5^4+1=2\cdot313\). Its exact dyadic span is six and it spends one charge. The [exact replay](check_q5_s2_core_terminal_roots.py) certifies **95 forbidden odd prime divisors of \(m\)**. In particular every prime below 23 is forbidden, so \(m=1\) or \(m\ge23\).

For each prime \(\ell\mid m\), \(5^{4\ell}+1\mid5^{4m}+1\). The replay verifies that an ordinary prime dividing the smaller number has a forced downward path ending at a forbidden \(2\bmod3\) label, or at a shift containing a squared ordinary factor. For example, \(\ell=3\) forces \(390001\to109\to11\), and \(\ell=5\) forces \(241\), whose shift contains \(11^2\). The large primality witnesses for \(\ell=7,11\) use complete exact Pocklington factorizations; their two leading vertices differ by a unit downward shift and have closely related factorizations of \(p-1\). The replay uses LTE for \(\ell=313\), since an odd core seed with \(313\mid m\) would contain \(313^2\). The [output](q5-s2-core-terminal-roots.out) lists all 95 exclusions.

## Exact terminal choices below 32,768

An ordinary core terminal \(p\) obeys \(5^{4m}\equiv-1\bmod p\). Its order for base 5 has two-valuation exactly three, and its odd part divides \(m\). In particular \(p\equiv1\bmod8\), giving \(p\equiv1\bmod24\) when combined with the residue restriction. The replay scans this progression through \(2^{15}\), certifies all prime and order tests, rejects odd orders with a forbidden factor, and rejects closures with ordinary collisions, negative labels, or overlap with the inherited \(313\) subtree. The exact possible low rows are

| Terminal \(p\) | Order of 5 | Required divisor of \(m\) | Span | Charge | Subtree gain |
|---:|---:|---:|---:|---:|---:|
| 313 | \(8\) | \(1\) | 6 | 1 | \(320/313\) |
| 11113 | \(8\cdot463\) | 463 | 9 | 2 | \(12800/11113\) |
| 12073 | \(8\cdot503\) | 503 | 9 | 2 | \(12800/12073\) |
| 21193 | \(8\cdot883\) | 883 | 10 | 2 | \(25600/21193\) |
| 30937 | \(8\cdot1289\) | 1289 | 8 | 3 | \(32000/30937\) |

These are membership equivalences in any actual witness: a listed label is a core terminal exactly when its displayed divisor divides \(m\). The order condition suffices in the converse direction because \(m\) is odd. Each row has \(v_p(5^{4d}+1)=1\) at its required divisor \(d\), checked modulo \(p^2\), so additionally \(p\nmid m\) whenever the row is forced. The output gives every forced subtree. The \(21193\) row overlaps \(11113\) through \(7\) and \(12073\) through \(19\). Consequently \(883\mid m\) excludes both \(463\mid m\) and \(503\mid m\).

The table partitions numerical core cuts at \(2^{14}\) and \(2^{15}\). Every current core frontier outside the applicable terminal row must later acquire an ordinary supplier. A forced set of terminal rows uses the sum of its spans and charges and the product of its gains. If its product of gains is at least the strict bound \(2/R\), \(R=5^w/2^{\lfloor\log_2(5^w)\rfloor}\), that ownership case is already impossible.

All five low rows have \(p\equiv9\bmod16\). Since \((5^{4m}+1)/2\equiv9\bmod16\) for odd \(m\), the number of core terminals congruent to \(9\bmod16\) is odd. Thus an even number of actual low rows requires an odd number of high terminals in that residue class. Such terminals are uncharged: their exact two-valuation in \(p-1\) is three, whereas a charged terminal has valuation at least four by quadratic reciprocity for 5.

## Further root-count consequences

There is at least one distinct ordinary core terminal for each divisor \(d\mid m\). Indeed
\[
  \frac{5^{4m}+1}{2}=\frac{\Phi_8(5)}2
       \prod_{\substack{d\mid m\\d>1}}\Phi_{8d}(5),
\]
and every factor on the right exceeds one. Distinct factors share no ordinary prime in a witness because the core seed is squarefree. The factor \(d=1\) accounts for 313. In particular a core with exactly two terminals requires \(m\) prime, and the total span gives \(\tau(m)\le D-5\), where \(D=\lfloor\log_2(5^w)\rfloor\) and the mandatory 313 subtree uses six units. These bounds do not assume a shape for any other subtree.

## Congruence of the terminals outside the inherited factor

More generally, let \(q\) be odd and \(e=km\) with \(k=2^s\) and odd \(m>1\). Suppose the ordinary part of \(q^e+1\) is squarefree. Remove all seed prime factors of \((q^k+1)/2\) when \(s\ge1\), and let \(U\) be the remaining ordinary terminal labels (assuming no ordinary factor is omitted). The uncharged prime \(q\) cannot divide the seed. Then
\[
 P=\prod_{p\in U}p=\frac{q^{km}+1}{q^k+1},\qquad
 v_q(P-1)=k,\qquad P\equiv1-q^k\pmod{q^{2k}}.
\]
The quotient is an alternating polynomial in \(q^k\) with constant term one and linear coefficient minus one. If every label in \(U\) is charged at the root, put \(j_p=v_q(p+1)>0\) and \(M_p=(p+1)/q^{j_p}\). Reduction modulo \(q\) makes \(|U|\) even. Therefore
\[
 P=\prod_{p\in U}(1-q^{j_p}M_p).
\]
In particular \(j_{\min}\le k\). If \(j_{\min}<k\), then the least local charge is attained at least twice, because the coefficient at that charge is minus the sum of the corresponding units modulo \(q\). If \(j_{\min}=k\), those units must sum to one modulo \(q\).

In the \(q=5,s=2\) branch, each core terminal is \(1\pmod{24}\), so its dyadic span is one. As \(5\equiv-1\pmod3\) and all children are positive modulo 3, its local charge is even. Thus if all terminals except 313 are charged at their roots, there are an even number of them. Either at least two have charge two, in which case their corresponding units sum to zero modulo 25, or the least charge is four, in which case the corresponding units sum to one modulo 5. For the charge-two case, expand the product modulo \(5^4\); terms involving two charged factors already vanish there. These necessary conditions hold independently of the size and depth of every subtree.

A charge-two root cannot be a leaf, since \(2\cdot5^2-1=49\). A charge-four root cannot be a seed leaf either. Its candidate is the prime \(1249\), and the order of 5 modulo it is \(624=16\cdot39\), whose two-adic valuation is four. Thus in an all-charged extra-terminal configuration, the low-charge alternative above forces two distinct internal charged roots of charge two, or at least one internal charged root of charge four. Exact verification of the order uses \(5^{624}\equiv1\pmod{1249}\) and \(5^{624/r}\not\equiv1\) for \(r=2,3,13\).
