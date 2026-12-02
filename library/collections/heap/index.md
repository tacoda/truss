<!-- source: library/collections/heap/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Bounded min-heap

Use a caller-owned slice as a priority queue. Entries come out in ascending priority, with the smaller value first when priorities tie. Duplicate pairs are allowed. Start with an empty cursor and maintain the live slice through the heap operations.

## Contract guarantees

A successful insertion or removal changes the live count by exactly one. Peek returns the exact head, and pop returns that same head from before the update. Rejection preserves the cursor and backing slice.

Heap order across updates and preservation of all entries as a permutation remain open proof obligations. The native suite checks removal order and retained entries, including tied priorities.

[Contract](../../../library/collections/heap/heap.truss.md) · [Native and replay cases](../../../library/collections/heap/package.tests.md)

```sh
truss test library/collections/heap
```
