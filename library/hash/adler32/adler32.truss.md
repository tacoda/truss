<!-- source: library/hash/adler32/adler32.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
contract Adler32 {
    // Start at 1. Continue with the returned checksum for the next chunk.
    function update(previous: UInt32, input: &Slice<UInt8>) -> UInt32 effects { read(input) }
        ensures if input.len == 0 { result == previous } else { true }
        terminates
}
```
