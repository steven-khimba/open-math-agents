# Certified 177-frontier resumable bridge

`erdos1052-a55-certified-177-frontier-resumable-bridge.py` is a new,
fixture-only bridge from the frozen 189-item certified frontier to the frozen
177-item view. It is intentionally separate from the existing 189-item bridge:
an already-created 189-item suffix keeps its original genesis and cannot be
reinterpreted in place.

## Two immutable certificate boundaries

Qualification first invokes the pinned, audited 193-to-189 bridge. That replay
reconstructs the original 21,273-operation cursor and its four administrative
certificate events. The new bridge then independently reruns the pinned
upper-bound certificate and rebuilds the published 177-item artefact exactly.
It accepts the boundary only if the rebuilt document equals the immutable JSON
byte-for-byte as a decoded canonical document and the source bundle remains
unchanged.

The twelve new removals are applied in descending 189-source-index order:

```text
187, 170, 168, 160, 142, 141, 129, 113, 92, 63, 62, 60
```

Every event binds its complete before and after ordered-work digests, removed
work digest and state ID, exact rational proof record, and proof script, note,
output and result hashes. The genesis retains the four earlier events unchanged
in a distinct `original_193_to_189` lineage layer, then records the twelve new
events in `source_189_to_177`. Its 177 ordering links every remaining item to
both its 189-source index and its original 193-source index.

These sixteen boundary events are certificate administration, not newly
invented search operations. The original operation count, head, totals and
historical exact-event list remain unchanged. A new v3 or v4 suffix starts at
sequence 21,273 with the new genesis digest as predecessor and a fresh cache
identity whose initial maps must exactly clone the pinned source cache.

## Resume and validation

Every validation independently reconstructs the complete expected genesis from
the pinned sources and requires exact equality. It also checks the descriptor,
cache identity and monotone map extension, engine schema and registry binding,
store scope and limits, semantic-boundary state digest, control identity, and
initial durable head. The suffix is explicitly independent and non-mergeable.

The module exposes only `selftest`. There is no production runner creator,
publisher, or search command. The self-test uses temporary directories and
covers incomplete creation cleanup, post-publication recovery, locally rehashed
event/order/work tampering, one real bounded v3 and v4 operation, committed
segment crash recovery, exact retry idempotence, replay, and source immutability.

The authoritative command is:

```text
python3 research/erdos1052/erdos1052-a55-certified-177-frontier-resumable-bridge.py selftest
```

Its success marker is:

```text
certified 177 frontier resumable bridge fixture self-test: ok
```

## Fixed scope

This bridge is permanently scoped to the audited 177-item artefact and exactly
the twelve upper-bound closures recorded there. It does not silently apply the
four later whole-state closures, it does not claim the remaining 177 items are
solved, and it does not claim the a=55 case or Erdős 1052 is solved. The trust
model is a cooperative local filesystem; no authenticated external witness is
claimed.
