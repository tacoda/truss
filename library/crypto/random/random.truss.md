<!-- source: library/crypto/random/random.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
enum EntropyStatus { EntropyFilled, EntropyTooLarge, EntropyUnavailable }

contract Random {
    // Request one draw from the host cryptographic random generator.
    // A provider only publishes its scratch bytes after successful completion.
    function fill(output: &mutable Slice<UInt8>) -> EntropyStatus effects { host_io, write(output) }
        ensures match result {
            EntropyFilled => output.len <= 256,
            EntropyTooLarge => output.len > 256 and unchanged(output),
            EntropyUnavailable => output.len > 0 and output.len <= 256 and unchanged(output),
        }
}
```
