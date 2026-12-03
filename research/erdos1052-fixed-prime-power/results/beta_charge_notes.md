# Three-forest 5-adic charge restrictions in case beta

Let the repeated part be (5^e) with (e) odd. In case beta,
(a=2m), (m=2k+1), (5
mid m). Assume (kge12) and use the
seven forced connected stem blocks from Mason Hargrave's Theorem 4.
The prime (3) is supplied once by (5^e+1), and every other ordinary
prime is (1mod3).

For the coprime Aurifeuillean factors
(A_pm=2^m+1pm2^{k+1}) and the core source (C=5^e+1),
assign each ordinary prime to the forest of its unique source.
Let (u,v) count the powers of (2,5) supplied in a forest, and
let rho be the product of ((p+1)/p) over its ordinary members.
Then
[
 A_pmho_pm=2^{u_pm}5^{v_pm},qquad
 (1+5^{-e})ho_C=2^{u_C}/5^w,qquad
 w=v_-+v_+=e-v_C,qquad u_-+u_++u_C=2m+1 .
]
Both seed forests have abundance (<3/2) since the normalized
core contribution exceeds (4/3).
If (v_+=0), (u_+ge m+1), giving abundance at least (2^{m+1}/A_+),
which exceeds (3/2). If (v_-=0), the interval forces (u_-=m)
and the two identities are precisely the hypotheses of the
already verified neutral_group_impossible theorem.

## Small positive charges

Write (h(p)=(p+1)/(p-1)). A parent chain rooted at (p) has
abundance at most (h(p)), since successive primes grow at least
from (p) to (2p-1). Bounds may overcount chains that coalesce.
All roots outside (3,7,31,127) with no (5) cost are Mersenne
primes of odd exponent at least 13, since (2047) is composite.
Their combined chain factor is at most (3072/3071) by summing
(2^{1-t}) and using (prod(1-x)ge1-sum x).
The (A) forests cannot include (3).

For (v=1) the abundance required lies between
((5/4)/(1+2^{-12}+2^{-25})) and ((5/4)/(1-2^{-12})).
Without (7), an upper bound is (h(31)h(127)(3072/3071)h(19)),
too small. With (7), the whole stem ((7,13,103)) occurs.
Every other stem except ({499}) multiplies the abundance by at
least (400/397), exceeding the upper endpoint. The ({499})
stem costs three powers of (5), also impossible. The next parent
of (103) is at least (823), since (205,411) are composite and
any additional odd factor beyond (103) makes it at least (1029).
If there is a cost-one root it is at least (1279), since (19,79)
are in other forests and (319=11cdot29).
Thus the bound ((128/103)h(823)(3072/3071)h(1279)) is too small.

Charges (2,3,5,6) have no dyadic normalization in the permitted
interval. Charge (4) would give a ratio near (625/512), excluding
((7,13,103)). Put (G=(19,37,73)), (H=(31,61)),
and (J=(79,157,313)). If present their next parents are at least
(1459,487,2503), respectively. For (73) the smaller pure candidates
are (145,291,583,1167), all composite. An additional factor (5)
gives (729) or at least (1459), and an additional ordinary factor
is at least (13) since (3,7) are absent. For (61) the smaller pure
candidates are (121,243); for (313) they are (625,1251).
Additional odd factors cannot improve either bound.

Charged chain roots satisfy (p+1=2^b5^j) with (b+j) odd.
Cost-one roots start at (19,79,1279), and cost-two, cost-three,
and cost-four roots are at least (199,499,1249), respectively.
The verifier maximizes the root factors under charge cap four,
allowing repeats conservatively for later roots. It successively
tests (G) absent, (G) present and (H) absent, (G,H) present
and (J) absent, and all present. Even the last case gives
[
 ho(Gcup Hcup J),h(1459)h(487)h(2503)h(127)
 rac{3072}{3071}h(199) < 1.215 ,
]
below the required abundance. Hence (v_pmge7).

## Exact partition restriction

For all (14le wle34), use (v_pmge7), try every charge split,
and normalize each required ratio using (5^v/2^i), where (i) is
one of (lfloorlog_2 5^vfloor) and (1+lfloorlog_2 5^vfloor).
The ratio intervals follow from
(1-2^{-12}<A_pm/2^m<1+2^{-12}+2^{-25}).
Every assignment of the seven connected stem blocks is checked
against the three exact abundance capacities and charge budgets.
In the core forest count also the powers of two spent by the
assigned chains, plus three spent by the source and (3+1).
All splits fail, proving (wge35).

Hargrave's rational chain computation gives individual rounded-up
caps (U_i) for the seven anchored leaves and a rounded-up total
cap (T=1.0037290365) for every other leaf. If an assigned forest
has chain cap (U_g) and required ratio (R_g) excluding (3)
and the core factor where appropriate, a necessary inequality is
(prod_gmax(1,R_g/U_g)le T).

The pair (v_-=16,v_+=19), with
(u_-=m-37,u_+=m-44,u_C=82), survives even this stronger relaxation.
Assign stem blocks beginning at (19,127,499) to (A_-);
(31,79,199) to (A_+); and (7) to (C) in addition to (3).
The verifier checks strict slack at (m=1993,e=601) and at the
limiting normalized values. The fractional parts of (vlog_2 5)
are dense because (log_2 5) is irrational. Thus independently
choosing both charges large and close in normalized ratio
leaves arbitrarily large charge splits feasible in this relaxation.
This is a numerical model of inequalities, not a prime cascade.

## Bound on e for fixed exported charge

Put (U=u_C), (R=2^U/5^w), and (N=U-2). The core forest has
at most (N) ordinary primes, since its source and (3) spend
three powers of (2) and every other member spends at least one.
Also (U=1+lfloor wlog_2 5floor) because (1<R<2).
List the members increasingly as (p_1,ldots,p_n), write (P_i)
for their prefix abundance, and (D_i=prod_{jle i}p_j).
The full product (P) is (R/(1+5^{-e})). Every prefix has
(5)-free denominator, so (R-P_ige1/(5^wD_i)).

Assume (5^ege4cdot5^w(8Ncdot5^w)^{2^N-1}).
Inductively (D_ile(8Ncdot5^w)^{2^i-1}). At each step
(P-P_ige1/(2cdot5^wD_i)). For (p=p_{i+1}ge2N) the remaining
abundance increases by at most (4N/p), since (P_i<2) and
((1+1/p)^N-1le 2N/p). It follows that
(p_{i+1}le8Ncdot5^wD_i), and this inequality holds trivially
when (p_{i+1}<2N). At (i=n) the same lower bound for (P-P_i)
contradicts equality. Therefore
[
 5^e < 4cdot5^wigl(8Ncdot5^wigr)^{2^N-1}.
]
A fixed exported charge bounds the core exponent even without a
factorization of (5^e+1).

Source for the beta case and forced stem blocks
https://doi.org/10.5281/zenodo.24713536 (Hargrave, version 4).
