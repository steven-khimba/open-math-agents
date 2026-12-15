# Cached continuation with the exact timeout-state prune

[`erdos1052-a55-cached-timeout-prune-driver.py`](erdos1052-a55-cached-timeout-prune-driver.py)
is a separate opt-in layer over the audited cached-v1 driver. It does not
change the generic enumerator, checkpoint manager, cached-v1 driver, original
frontier, or cached-v1 frontier/cache.

The layer recognises only the exact 384-digit denominator in
[`erdos1052-a55-simple5-timeout-support-exclusion.py`](erdos1052-a55-simple5-timeout-support-exclusion.py)
and only when the remaining budget is at most 17. The certificate gives 17
pairwise-coprime nontrivial support blocks and proves that two are composite
non-powers. The denominator therefore needs at least 19 distinct future
bases. The literal-hash-pinned checkpoint manager calls the support callback
only after excluding overlap between the denominator and every already-used
base, and each new odd base costs at least one dyadic unit. Hence the exact
state is impossible when the budget is at most 17.

On every load, the driver runs the certificate in an isolated Python process
and explicitly rechecks block recomposition, pairwise coprimality, the two
non-power witness positions, the 19-base count and the gcd split. Production
initialisation also ran the independent enumerator provenance replay, which
reached the target before factorisation. Literal SHA-256 pins cover the cached
base driver, checkpoint manager, certificate and provenance replay. A factor
callback guard in every retained globals mapping aborts if callback ordering
ever tries to factor the reserved denominator.

Migration creates a fresh exact frontier clone and cache behind the ordinary
cached-v1 inner descriptor, then publishes a separate outer descriptor last.
All artifacts are distinct and locked. Missing or mismatched descriptors,
cache identity, implementation hashes or certificate replay fail closed.

An independent adversarial audit passed driver SHA-256
`5d418ec94a0b4eec67e0eb799a056b762c5057fc14e7f9fbc81ba70fd7c55903`
with no blocker to one bounded run. Compilation, the scoped self-test and the
45-second-guarded provenance replay passed before that run.

## The single bounded run

Exactly one continuation was attempted with one task, a 30-second wall-clock
limit and a 512 MiB sampled Python RSS limit:

```bash
python3 research/erdos1052/erdos1052-a55-cached-timeout-prune-driver.py \
  resume research/erdos1052/checkpoints/a55-simple5-cached-timeout-prune-v1-run.json \
  --max-tasks 1 --memory-mib 512 --wall-seconds 30
```

The run replayed the path, durably stored 15 complete factorisations and 580
prime-power classifications, reached the exact audited denominator, printed
the `19 bases > budget 17` prune, and then the concurrent wall-clock guard
expired. It exited 124 with:

```text
audited timeout support prune: 19 bases > budget 17; denominator=503859007709007054082585576269691016342305398063900013862292412588970044049877600254058253577742125536111416040216088831696625458870735554044398287314334896522412637222912943960082153399220092898254653431758656202149485168431119437066561187771112889969246112264175139356469623378651259250780529849550347898601295142048494495770954667968710847378517488084852735573824168748662867413701
wall-clock limit reached after 30s; checkpoint remains pending
```

Because `process_one` had not returned, the manager correctly made no
checkpoint commit. Authoritative status remains 12 pending states, zero
completed tasks, 14 enumerator visits, zero recorded support prunes and no
solution. The support prune was observed in the process transcript but is not
claimed as a completed subtree. The durable sidecar retains the 15 factors
and 580 classifications under cache identity
`ceccf5de-b54d-49c7-92c4-c41aff506872`.

The new frontier SHA-256 is
`b669893ff07730bdaf5ab84bb30c2a2dd8411684f424a531fb2fba079cac32f0`;
the new cache file SHA-256 after the run is
`68f1e42ccd8c06bad0ce6d80187dde2446d40888b4cc65f62c903e93785a85d7`.
The original frontier remains `e13d07f...`, cached-v1 frontier remains
`b669893f...`, and cached-v1 cache remains `dcf1b77b...`. Process inspection
found no live GP child. The unchanged bounded attempt was not retried.

This is one exact-state prune and durable computational progress. It does not
complete the pending parent, the simple-5 phase, or exponent 55.

## One state-changing continuation

Because the first run had durably populated the formerly empty sidecar, one
further continuation was authorised with that exact cache, a 45-second wall
limit and the same 512 MiB RSS limit. It was executed once and was not retried:

```bash
python3 research/erdos1052/erdos1052-a55-cached-timeout-prune-driver.py \
  resume research/erdos1052/checkpoints/a55-simple5-cached-timeout-prune-v1-run.json \
  --max-tasks 1 --memory-mib 512 --wall-seconds 45
```

The saved cache replayed the old path quickly, the exact 19-base prune fired,
and the search continued beyond it. It completed six additional large exact
factorisations and 422 additional prime-power classifications. The last
logged factorisation, which completed before the timer fired, was

```text
1497602211591560841019129283089128471417126319089591495684831735469439709669727140057360683396220409256963418927008118242502416390044912150214436068929967651582903670454754212388667829014330112064082680622779154492747594807993280765955955052003206174870654101295393
```

with certified factors
`3^154 11^48 29^5 59^2 227 331 683 2971 4999 5393 25391 49391
41275621 48912491 7241830529 56089752671707511
43566774524335144948371487 39170694337062518001758950746875173`.
The timer then printed `wall-clock limit reached after 45s; checkpoint remains
pending` and exited 124. There was no unfinished named factorisation in the
log: the newly observed bottleneck is the breadth of the post-prune candidate
sweep and its succession of large residual factorisations/classifications,
not the previously excluded 384-digit denominator or one identified stuck
factor.

Authoritative status after this continuation is still 12 pending states, zero
completed tasks, 14 checkpointed visits, zero recorded support prunes and no
solution. The parent stays pending because the complete subtree did not
return. The cache now contains 21 factorisations and 1,002 classifications;
its file SHA-256 is
`0374bf781a78561911cb8f90e7c739468df2b5af8ad330e1921ad013c083aca8`.
The frontier remains
`b669893ff07730bdaf5ab84bb30c2a2dd8411684f424a531fb2fba079cac32f0`,
and all original/cached-v1 hashes remain unchanged. No GP process remained.
This is durable cache progress only and no broader exclusion is claimed.

## Transactional one-level refinement

After the two bounded completion attempts, a different operation was tried
once: transactionally refine the first pending subtree by exactly one row,
using the same certified cache and 45-second/512 MiB guards.

```bash
python3 research/erdos1052/erdos1052-a55-cached-timeout-prune-driver.py \
  refine research/erdos1052/checkpoints/a55-simple5-cached-timeout-prune-v1-run.json \
  --max-tasks 1 --depth 1 --memory-mib 512 --wall-seconds 45
```

This operation succeeded in 0.47 seconds and committed atomically. Parent
state `36fcd68303fceace6d36850d908a6df96e98fb3e88630b42da5dc563ca204074`
at tail depth 2 was replaced by eight depth-3 child states. The refinement
ledger records eight new visits, zero support prunes, zero solutions and an
ordered `refine` operation. The other eleven pending states were preserved,
so the exact frontier now contains 19 pending states, zero completed tasks,
22 enumerator visits, zero recorded support prunes and no solution.

No factorisation or classification was needed: the cache remains exactly 21
factorisations and 1,002 classifications with file SHA-256
`0374bf781a78561911cb8f90e7c739468df2b5af8ad330e1921ad013c083aca8`.
The committed frontier SHA-256 is now
`18658a3fb6b0df8867b23ef9d1a99adf72bd1efdb10dfda61d237ffb73b32ec8`.
No GP process remained, and the original and cached-v1 artifacts are still
unchanged. This is a safe subdivision into smaller tasks, not completion or a
global exclusion.

## Three further guarded refinements

Three additional transactional depth-1 refinements were then authorised,
each as a separate process with a 15-second wall guard and the 512 MiB RSS
watchdog. All three returned successfully in about 0.48 seconds; none timed
out or encountered an error, and pending growth remained moderate:

1. Depth-3 parent
   `903917443ba87dccaff0502722e2981fa95dd20220a26d26b37a0ea957edabd3`
   was replaced by 11 depth-4 children. It recorded 11 visits and moved the
   frontier from 19 to 29 pending states. Frontier SHA-256 became
   `cc511bf2432f60ea6541404bf55e7f20032510d6d2edb9af8c43593baf7f3da8`.
2. Depth-4 parent
   `e780fa2c788b437d169cbd03248292bd7483d494407a6aa56c5a7262260faec9`
   was replaced by nine depth-5 children. It recorded nine visits and moved
   the frontier from 29 to 37 pending states. Frontier SHA-256 became
   `d359d70ddb2d1bf8e0107b71f479abeb1e840f096a251ac268561c5cbb7a6e55`.
3. Depth-5 parent
   `8799a354b81405ce9f7e2f2b0200ee2d99dc6d733be0988de05f4862de44d814`
   was replaced by 11 depth-6 children. It recorded 11 visits and moved the
   frontier from 37 to 47 pending states. Final frontier SHA-256 is
   `1d043278e8793e6fec1db16a05199a57dde6d493c4f36d50a9ab588815d5f7a8`.

Each refinement records zero support prunes and zero solutions. Authoritative
final status is 47 pending states, zero completed IDs/tasks, five total
refinement operations in the inherited ledger, zero completion operations,
53 enumerator visits, zero recorded support prunes and no solution. The cache
was not touched: it remains 21 factorisations and 1,002 classifications at
SHA-256 `0374bf781a78561911cb8f90e7c739468df2b5af8ad330e1921ad013c083aca8`.
No GP process remained, and all original/cached-v1 artifacts are unchanged.
These commits only subdivide one path into smaller pending tasks; the ledger
proves no subtree completion.

## Refinement stopped at the pending-state cap

Up to eight more depth-1 refinements were authorised, each in a separate
process with a 10-second wall limit and 512 MiB watchdog, with a mandatory
stop once pending states exceeded 150. Five commits succeeded in roughly
0.5 seconds each; the fifth crossed the cap, so the remaining three were not
attempted:

1. Depth-6 parent
   `fd44d360f9b8ee4dcfd1da0812002f0f810c22206ad853e068df944b99855386`
   became 14 depth-7 children: 47 to 60 pending, 14 visits, frontier SHA-256
   `c5d8731f65e4a7c45dbc4046e13340c11ef58d5a3e470c38a660a9e83ac01eb0`.
2. Depth-7 parent
   `e313cffab6407d7579f2aee7fa6067288dbe81dc8ae6b3a8b8137bab935148e5`
   became 17 depth-8 children: 60 to 76 pending, 17 visits, frontier SHA-256
   `be6daaffe28e63eae967fb3af412c954ca848f5ba7c0880bd6d55805b5124250`.
3. Depth-8 parent
   `58417fd574cce764a70ed01b3d76e4910f6ab0dfdd1158d18b49096543dc9ea0`
   became 22 depth-9 children: 76 to 97 pending, 22 visits, frontier SHA-256
   `7b5105727e0962e290d3bca1ac614163e9d3e83e438980298d9d495cbbd89fd3`.
4. Depth-9 parent
   `59206e7b06936d3582d165242f34c9d2396bc627c77157927ec27c452f3b5fea`
   became 31 depth-10 children: 97 to 127 pending, 31 visits, frontier SHA-256
   `2a275f0bfa6b303810c17351ae172b29402ed79066bd5742cb46cef5fbb3c4b5`.
5. Depth-10 parent
   `9d523dc37fa429d213e87159f7a64afe400822d426c26cc5ae8972ea0578a324`
   became 60 depth-11 children: 127 to 186 pending, 60 visits, frontier SHA-256
   `44c3ca2ddfad13755d94139caf9cdfede11b268a1d244c1ad8e8ca2fcb28f502`.

The final commit triggered the explicit `pending > 150` stop condition. No
refinement timed out or errored. Every entry records zero prunes and zero
solutions. Final authoritative state is 186 pending states, zero completed
IDs/tasks, ten total refinement operations, zero completions, 197 visits,
zero recorded support prunes and no solution. The cache is unchanged at 21
factorisations and 1,002 classifications, SHA-256
`0374bf781a78561911cb8f90e7c739468df2b5af8ad330e1921ad013c083aca8`.
No GP process remained. This is controlled frontier subdivision, and the
absence of completion entries means no subtree completion is claimed.

## One depth-11 completion attempt

With the first pending task reduced to depth 11, exactly one completion was
attempted using the existing cache, a 45-second wall guard and the 512 MiB
watchdog. No further refinement or retry was made.

The cached path again reached and applied the exact 19-base prune. It then
durably added two complete factorisations and 141 classifications before
timing out while PARI was factoring the following integer:

```text
1462380308045471648509990743187511701216501447877926074614867300842546398644556873224133768633603124085908407908726556471748916457321921019020062466802516676858509505681899673429372620518138312722274556684853479647502062808946001941158557162993296082914967188029863
```

There was no subsequent `PARI factored` line, and the exact value is absent
from the durable factor map. The wall guard exited 124, reaped GP and left the
depth-11 task pending. Thus the current concrete bottleneck is this unfinished
large factorisation.

Authoritative checkpoint state is unchanged at SHA-256
`44c3ca2ddfad13755d94139caf9cdfede11b268a1d244c1ad8e8ca2fcb28f502`:
186 pending states, zero completed IDs/tasks, 197 visits, zero recorded prunes
and no solution. The cache advanced from 21 to 23 factorisations and from
1,002 to 1,143 classifications; its new file SHA-256 is
`53c922f1c7205fd98a47c6d4b3a3afffc6d62362ddf64ca7cf7ac83e671c26ef`.
No GP process remained, and original/cached-v1 artifacts are unchanged. This
is durable cache progress, not subtree completion or a broader exclusion.
