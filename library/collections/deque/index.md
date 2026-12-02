<!-- source: library/collections/deque/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Counted deque

Use both ends of a bounded queue and index its live values from the front. Keep the deque cursor with its caller-owned backing slice. Every slot can hold any `UInt64`, including zero.

## Contract guarantees

Successful mutations establish the exact cursor change and the slot or value selected, including when the deque wraps. Rejected mutations preserve both the cursor and the backing slice. Reads outside the live range and pops from an empty deque return no value.

On insertion the contract identifies the new value at the selected slot. Native cases check preservation of the other slots.

[Contract](../../../library/collections/deque/deque.truss.md) · [Provider proof](../../../library/collections/deque/inline/package.proof/index.md) · [Native cases](../../../library/collections/deque/package.tests.md)
