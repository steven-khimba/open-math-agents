# Two distinct entries at determinant three

**Computer-assisted paper result.** The two-entry component in [Shapes](Shapes.md) cannot occur, even with a separate closed pair 9,5. The searches allow every exponent ≥2. They do not require the power-of-two restriction in [NetTwo](NetTwo.md).

Write x<y for the two repeated bases in the nonunit component. Each receives one binary copy and one from the other group, with the remaining copies supplied internally. Let X and Y be the abundances of their groups, c and d the dyadic costs, and h,k their payments to the pair (zero without it, h+k≤1 otherwise). The pair, when present, is counted separately. Put L=2 without it and 3/2 with it. Then

    X = 2^c 3^h y / x²,       Y = 2^d 3^k x / y²,       XY < L.
    X²Y = 2^(2c+d) 3^(2h+k) / x³.                              (1)

In particular y<x² since c≥1 and X<2, and c≤bit_length(x). Squaring the first equation eliminates y from the weighted product. This lets us locate x before searching for y.

## Locating x

By [Anchor](Anchor.md), x<2^49. The bound XY<2 implies c+d≤147. Expose all simple rows outside the pair through 2x−2 as in [Cube](Cube.md). At most 149 simple rows can pay x or y, since the binary group has one copy of each. For each of the two targets the simple starts are distinct integers 2mb−1, b=x or y. Paths above these starts cost at most 7/(x−1) in log abundance for each target, using the first 149 harmonic terms. With visible abundance A, b visible roots and D unused external copies for the pair, use

    H=floor((2b+42+2D)/(1−A/L))+1.

Indeed if 2x−2>H and the next simple row exceeds H, the charged paths cost at most 28/H and the other paths at most (2b+8+2D)/H. Each of the two repeated powers costs at most 1/x² and the binary row costs at most 1/(xy−1), since the seed supplies xy after processing. Together they cost less than 6/H. Thus every possible prefix is reached by the search, with x between ceil((seen+2)/2) and floor((H+2)/2) at the completed cutoff.

Assign visible roots to the x, y or binary group. A simple subtree belongs to the group of its root. If the pair still needs a copy, assign an extra factor 3 to the group that will pay it. Let P,Q be the resulting products for the x and y groups. With U,V their unseen abundances and i,j their unseen costs, cancellation gives

    U=2^i P y/x²,    V=2^j Q x/y²,    t=2^(2i+j) P²Q=x³ U²V.

Both repeated rows remain unseen. Hence 2i+j≥3, x³<t<4x³ and t A² < L² x³. The log of U²V is at most twice the total remaining log abundance, bounded by 2(2b+42+2D)/(2x−2). For x>200 the code checks 2b+42<x. Applying exp(z)−1≤2z at z=log(U²V)/3 gives floor(t^(1/3))−x≤2b+46. Integer cube roots are verified by cubing. [double_entry.py](double_entry.py) includes all small primes through 200 and obtains [210 paired and 15,832 unpaired candidates](double_entry.log). The lists are necessary supersets.

## A second cutoff recovers y

For the paired case and x≤200 the search can start from scratch. Try h,k and the integer 2c+d making (1) strictly between 1 and L². For larger unpaired bases [two_prefix.py](two_prefix.py) retains every admissible assignment at the first cutoff, starting with T=t/x³, remaining weighted cost r=2i+j, and roots P,Q. This avoids repeating a large search for each x.

Continue with just the two groups. Let T be the weighted abundance still needed and r the remaining weighted cost. At every prefix before the repeated rows, T>1 and r≥3. The next full power is at most

    J=floor(r/(1−1/T))+1,

because there are at most r remaining rows counting weights. Consider the cut after all rows smaller than y, or after 2x−2 if that initial cutoff is already greater. Both repeated powers exceed the cut. In extending to y only simple rows occur, with no possible payment to y. They can pay visible roots in their group, x (at most once from the y group), and any permitted copy to the pair. Enumerate these rows in increasing order through min(J,x²−1). At every prefix test whether the cut has been reached.

For a proposed split r=2i+j of the remaining costs, define u=x² times the visible x-group abundance divided by its full coefficient 2^c 3^h. Equivalently start at x²/P for the retained prefix, multiply by each additional x-group abundance, and divide by two to the power of the x-group cost remaining at that initial prefix. Then the residual abundances are U=y/u and V=T/U². At the cut all remaining powers exceed y. Thus

    0 < y−u = y(1−1/U) ≤ i,      0 < 1−1/V ≤ j/y.

These estimates follow by summing 1/(row+1) over the remaining rows. So only the integers in (u,u+i] through J need testing. For the retained prefix the program uses the stronger denominator max(y,2x−2) for the second inequality. At the initial cutoff it also requires AUV<2. The ceiling remains strict because the binary seed is outside the visible product.

## Completion and reproduction

After the cut [two_groups.py](two_groups.py) completes each group independently, in increasing order, with exactly its remaining cost and abundance. It enumerates both the repeated power and simple rows. Each simple successor is a power of two times a subset of available roots, copies of the group's own base, and the still available external factors. A base of exponent e must have exactly e−2 self-returns. Before e is chosen the numerical horizon bounds each charge. The repeated row costs one for even e and v₂(base+1) for odd e. Ignoring unverified direct payments from the repeated row and collisions between the independent completions only enlarges the search.

Run from this directory with Python and SymPy, assertions enabled.

```sh
python3 -B double_entry.py
python3 -B two_groups.py > two_short_all.log
python3 -B two_prefix.py > two_long_all.log
python3 -B two_checks.py
```

The [short runs](two_short_all.log) cover the paired cases and unpaired x≤200. The [large run](two_long_all.log) covers unpaired x>200. A simultaneous completion prints a line beginning with `match`. Check for zero such lines and a final `complete` record for each of the three runs. This is an arithmetic certificate with a paper proof of coverage. It does not treat the one-entry chain or fork.
