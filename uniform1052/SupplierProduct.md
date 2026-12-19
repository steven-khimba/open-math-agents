# A simultaneous product bound for shared suppliers

Let M_iq count the copies of q in X_i+1 for each odd full prime power X_i. All logs below are natural. Put

    t_i = log X_i − ∑_q M_iq log q
        = v₂(X_i+1) log 2 − log(1+1/X_i) ≥ log(3/2),
    η_i = t_i / log X_i.

The factor η_i lies in (0,1]. It is defined from the supplier alone. Let Δ be the physical rooted tree count.

**Paper theorem.** For any nonnegative supplier weights w_i≤1 and any K≥0 satisfying

    w_i ∑_q M_iq log q ≤ K t_i

for every odd row, set D_q=∑_i w_i M_iq. Then

    ∏_q max(1,D_q/(1+K)) ≤ Δ.                                  (1)

This allows full overlap across targets, multiplicities and arbitrary cycles. One can restrict the sum in the hypothesis to the chosen targets if the product is restricted to them. Binary copies are omitted from D_q.

### Proof

Use the [reach procedure](Frontier.md) in the full graph with the current set of forbidden odd targets S. Write R for the reached set including 2, B for its complement and b_q for the incoming copies from R to q in S. Then

    F = ∑_{q∈S} b_q log q = ∑_{i∈B} t_i + log V,

where V is the odd product paid by B to R. This is just cancellation of internal payments. The reached suppliers contribute at most F to ∑_{q∈S}D_q log q because w_i≤1. Unreached suppliers contribute at most K times the sum of their t_i and hence at most KF. Therefore some q in S satisfies b_q≥D_q/(1+K).

Start with all targets with D_q>1+K. Remove such a q as above and choose one of its b_q incoming copies from R. Flood the new reachable vertices without entering any remaining target. Every choice extends the existing parent assignment. The new reachable set is independent of that choice. The original weights and D_q are held fixed. Iteration proves (1).

### Two choices

* Set w_i=η_i and K=1. The contribution at every target is now the sum of the fractions η_i over its incoming odd copies. Thus the product of those sums divided by two over any subset is at most Δ.
* Give weight one to every odd row X_i≤Z and zero to the rest. Since ∑ M_iq log q=log X_i−t_i, take 1+K=log Z/log(3/2) for Z≥3. Writing N_q(Z) for all these copies,

      ∏_q max(1,N_q(Z) log(3/2)/log Z) ≤ Δ.                     (2)

  The factor has no dependence on the number of targets. For simple rows in [2^h,2^(h+1)) one can use the sharper denominator (h+1)log 2 / log(2/(1+2^(−h))). This strengthens [Trees](Trees.md) when many targets share suppliers. Unlike the distinct assignment argument in [Frontier](Frontier.md), no splitting of a supplier's weight between its prime factors is needed.

### Dense bands

In the notation of [Suppliers](Suppliers.md), let R be the retained rows in one band and let Q be **all** odd factors that are prime and divide some p+1 with p in R. Every q in Q has N_q(2X)>X/(q h⁴) and q≤2X/Y. Simultaneously,

    log Δ ≥ ∑_{q∈Q} log(X log(3/2)/(q h⁴ log(2X))).

Every summand is positive for sufficiently large h. In particular every medium target costs (log 2−o(1))h and every other target costs at least (1−o(1))log Y. The first lower bound uses q≤U=exp(h/log h), the second uses q≤2X/Y. The estimate applies even when all suppliers are shared. It gives a necessary determinant cost but does not bound Δ from above.

[Finite controls](supplier_product.py) use positive rational potentials on rooted multigraphs with prescribed row losses. The [output](supplier_product.log) covers 76,956 weighted cuts including overlapping suppliers. These graphs test the flow identities and selection bound, without assuming that they can arise from unitary perfect numbers.
