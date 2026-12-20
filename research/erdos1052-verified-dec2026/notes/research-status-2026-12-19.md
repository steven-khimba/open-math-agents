# Left to Solve · 19 December 2026

## Preservation and submissions

* The [#1052 aggregate](https://github.com/steven-khimba/open-math-agents/commit/d3eefa742c46202ecdaf1a162c675698fc37705b) now includes the three corrections to the original 68-file snapshot. The remote branch and local backup both resolve to the linked commit.
* [#935](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000130) is registered. [Database PR 741](https://github.com/teorth/erdosproblems/pull/741/files) already includes the ID. Palomar accepted all five registration requests on 19 December at 13:54 UTC. All five returned consent true, status review-ready and no public URL. Registry revision 3227 listed only #935 for Kearney. Check publication before making any further submission.
* The following research changes remain local. No new upstream submission was made.

## Formal and mathematical work

* [#1052](erdos1052-dec19.md) — the next reduction compiled and passed static checks. [The three-prime argument](erdos1052-dec19-three-primes.md) further restricts exponents divisible by 16 on paper. The uniform bound is open.
* [#939](erdos939/Solution19.md) has a negative answer at four using the cited preprint. The independent Lean kernel proof excludes every sum below 2^42. The sharper height estimate remains external.
* [#137](erdos137/dec19-progress.md) — the three-term search covers all middle values from 2 through 10^18. The count check and 31 independent prime witnesses passed. No hit was found. Longer blocks and larger middle values remain separate questions.
* [#938](erdos938/dec19-one-square-candidates.md) — both unresolved intervals passed the two complementary searches. Any additional powerful number written as a²b³ must have a > 10^7 and b > 10^8. Neither interval is fully certified.

## Palomar registration requests · 19 December

Each request used the approved review digest for the commit linked below. The API acknowledged each request and confirmed consent. Its separate consent digest field was null. Public IDs remain pending.

* [steven-khimba/palomar137 at 60110e1](https://github.com/steven-khimba/palomar137/tree/60110e1ac1320ac240488b3ea7ffed41cd544f03)
* [steven-khimba/palomar367 at fc7eca5](https://github.com/steven-khimba/palomar367/tree/fc7eca507e6365f073981286848dac09f1215be1)
* [steven-khimba/palomar393 at 7082638](https://github.com/steven-khimba/palomar393/tree/7082638a72023db7f8d315755b1fb1ab09503436)
* [steven-khimba/palomar936 at 54135e8](https://github.com/steven-khimba/palomar936/tree/54135e8a65b7e07f5342c5704538535021c88e47)
* [steven-khimba/palomarhall at c6d06e4](https://github.com/steven-khimba/palomarhall/tree/c6d06e4b743b0fd749d9f983d638c9e78c305331)

## Two-agent follow-up

* [#939 kernel follow-up](erdos939/Checked42.log) covers the entire 2^42 finite search. The [height audit](erdos939/height19Gap.md) explains why the released Lean estimate of 2^74 leaves a gap.
* [#1052 reciprocal bound](erdos1052-followup/README.md) formalises the harmonic estimate with sparse progression indices and the conditional contradiction for odd part one. Deriving its inputs from unitary perfection and handling the other odd parts remain open.
