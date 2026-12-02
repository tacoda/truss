<!-- source: library/memory/owned-buffer/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Owned byte buffer

Build a byte sequence you can move between operations and borrow for reading. Reserve capacity to extend the sequence without replacing its allocation.

## Contract guarantees

A successful append keeps the original bytes and adds exactly the bytes supplied. If they fit in the existing capacity, the allocation is reused. A failed append returns the original owner with its allocation, capacity, and contents intact.

A successful removal keeps the bytes on either side of the range in order and uses the same allocation and capacity. An invalid range returns the original owner unchanged. [Contract](../../../library/memory/owned-buffer/owned_buffer.truss.md) · [Provider proof](../../../library/memory/owned-buffer/inline/package.proof/index.md) · [Native case](https://github.com/finiteloop/truss/blob/main/library/memory/owned-buffer/tests/ranges/main.truss)
