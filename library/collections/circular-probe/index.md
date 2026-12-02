<!-- source: library/collections/circular-probe/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Circular probing

Use these lemmas and checked updates to reason about linear probing in a table that wraps at its end. The caller supplies the home position and marker representation. A zero cell marks an empty slot.

## Contract guarantees

A reachable marker has a route of occupied cells from its home within one turn. Filling a vacant slot preserves an existing route. Placing a marker at a proved first vacancy makes it reachable and preserves the supplied bound on marker values. A search that stops at a vacancy or after a full turn must already have passed any reachable marker for that home.

[Contract](../../../library/collections/circular-probe/circular_probe.truss.md) · [Provider proof](../../../library/collections/circular-probe/inline/package.proof/index.md)
