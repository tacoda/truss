<!-- source: library/hash/adler32/adler32.truss (main) -->

```rust
contract Adler32 {
    // Start at 1. Continue with the returned checksum for the next chunk.
    function update(previous: UInt32, input: &Slice<UInt8>) -> UInt32 effects { read(input) }
        ensures if input.len == 0 { result == previous } else { true }
        terminates
}
```
