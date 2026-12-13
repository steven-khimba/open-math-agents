# What a quantitative abc argument must distinguish

For any primitive 4-full solution the [coefficient calculation](through1302.md) implies c³ > 5212 R⁴, where R is the radical of abc. This gives a precise dichotomy. **Either the solution has quality greater than 1.4 or c exceeds 104479443157346315568529408.** Indeed, if c ≤ 5212⁷, then c³/R⁴ > c^(1/7), or c⁵ > R⁷. More generally, if the quality is at most 7/5, then c > (4D)⁷. This is a conditional height constraint. The exhaustive integer search still ends at 10²¹.

Run python3 abc_benchmark.py to fetch [NumberDB T62](https://numberdb.org/Abc-triples_of_high_quality) or pass a local copy of the page. The 241 rows in the run all satisfied the primitive identity and c⁵ > R⁷ by integer arithmetic. Five had every prime occurring at least twice and none had every prime occurring at least three times. This list is a comparison set. Its coverage is not an exhaustive theorem.

There were 70 examples with c³/R⁴ > 5212 and 55 with c/R^(6/5) > 1640. Even the stronger necessary inequality abc/R⁴ ≥ 1303 was met by five examples. One explicit obstruction to the latter universal bound is

    5²·23¹⁰·106531 + 7¹¹·11³·193⁴ = 2⁴·3¹⁹·17⁸·29.

Here abc/R⁴ exceeds 18018. Both 106531 and 29 occur only once. The result through 1302 clears the earlier single example, but leaves these larger ones.

Let S be the product of primes occurring exactly once in abc. A sufficient strengthening would be abc < 1303 S R⁴ for primitive triples above 10²¹. Every 4-full solution would have S=1. The maximum abc/(S R⁴) in this sample was between 18 and 19. This inequality remains unproved. A wide gap on a curated sample cannot justify extrapolation.
