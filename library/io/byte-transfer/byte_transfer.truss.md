<!-- source: library/io/byte-transfer/byte_transfer.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
contract ByteTransfer {
    // The offered bytes occupy [first, end). Only acknowledged progress
    // advances the cursor, even when an adapter reports an invalid count.
    function acknowledge_prefix(
        first: UnsignedWord, end: UnsignedWord, count: UnsignedWord, progress: Bool,
    ) -> UnsignedWord
        ensures if progress and first < end and count > 0 and count <= end - first {
            result == first + count and result <= end
        } else { result == first }
        terminates
}
```
