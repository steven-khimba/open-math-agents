# Charged vertex bound by path deletion

In the late \(3^{11}\) Fermat branch with first six leaves
\(11,19,23,31,47,127\) and seventh leaf either \(6143\) or \(8191\),
every retained ordinary vertex with positive 3-charge is below
\(2^{76}\). This improves the generic
\(2^{92}\) bound for this prefix, including the case where every later
leaf is neutral.

Suppose a charged vertex \(p\ge 2^{76}\) occurs. Delete it and all its
ordinary ancestors in the retained forest. Every child of a kept
vertex is kept, so the remaining labels still form an admissible
partial forest. The seven prescribed leaves survive, because ancestors
strictly increase in label. The normalized gain \(\rho'\) of the
retained forest after deletion uses at most four units of charge.

The deleted path starts at \(p\equiv2\pmod3\). Its first parent, if
present, is at least \(4p-1\), since \(2p-1\) is divisible by 3. For
any subsequent path starting at \(x\), the labels grow by at least
\(x\mapsto2x-1\), giving a telescoping gain bound
\((x+1)/(x-1)\). Thus the deleted gain factor \(G\) is at most
\((1+1/p)4p/(4p-2)=1+3/(2p-1)\). The original window gives
\[
0<2-\rho'=2-\rho+\rho(1-1/G)<2^{-117}+6/(2p-1)<2^{-74}.
\]

The [projection replay](charge-path-deletion.out) excludes that
four-charge window in 1,998,682 calls for seventh leaf 6143 and
3,413,314 calls for seventh leaf 8191. The [patch](charge-path-deletion.patch)
drops the requirements to spend the entire charge and to retain an early
nonpure vertex. It keeps the original label ceiling for positive charge,
which holds for all retained vertices by the earlier bound. Build the
patched copy of `hard-prefix-383/eight-tight.cpp` and run it with
`e11-fermat 74 7000000 0 1 0 23 31 47 127 p7`, once for each seventh
leaf, and with the optional charge environment variable unset.
