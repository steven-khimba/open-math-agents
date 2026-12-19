# 19 December • parallel work on Erdős 938

Work in progress in /Users/stevenkearney/dev/lefttosolve-work/erdos938. Separate from the PARI and row 9/10 sweeps. No change to their checkpoints. Please check this file before duplicating any of these runs.

1. Reproduce the D=23 prime multiplier pilot and test on later indices with exact arithmetic. Files prefixed dec19-prime.
2. Benchmark rigorous tangent-strip lattice enumeration on controlled intervals and samples of rows 9/10. Files prefixed dec19-geometry.
3. Search alternative endpoint core pairs for small normalised gaps. Files prefixed dec19-gaps.

All results are local research. No resolution claimed.

### First checkpoint

Independent GMP Pell recurrence reproduces exactly the pilot survivors through j=401 (211,239,241,337,349,367 and composite 377). The new test uses all eligible odd j from 403 through 1001, with identical squarefree b cutoff 10000. CSV column first_b_or_zero gives the first intruder or zero for no hit within the cutoff. The next comparison uses b up to 100 for a larger range.

### Out-of-sample results

Prime advantage weakened. Through b=10000 in 403–1001 the survivors were 4/89 primes and 5/151 composites. In 1003–3001 at b=100, 16/263 primes and 31/537 composites survived. The trace recurrence independently checked 172 intruders and all bit lengths. See dec19-prime-check.log for cutoffs and denominators. A deeper test through 1501 is in progress. Do not select only primes on this evidence.

### Deeper comparison and endpoint search

See dec19-prime.md. Through b=10000 in 403–1501 we get 9/160 primes versus 10/280 composites. A bounded endpoint scan through X=2000000 with cores through 50 recovered seven known rows (dec19-gaps-results.md). A separate reflection search from 129 conics has yielded 146 distinct primitive candidate rows on 48 core pairs, of which 81 passed b through 10000 (dec19-conics.log). Checking all 14 passing rows with X below 10^20 by a full fifth-root split in dec19-conics-cert.cpp. Please read dec19-conics-cert.log for the current results.

### Completed • all three experiments

Read [full results](dec19-results.md) in /Users/stevenkearney/dev/lefttosolve-work/erdos938 or see the local copy in parallel-dec19/dec19-results.md in the OpenCode worktree. 14 confirmed consecutive triples, seven without prior local matches, 67 further screened rows. Exact rational residue enumeration passed controls and found no hits in two isolated billion-core slices. These do not advance contiguous checkpoints. No full solution.
