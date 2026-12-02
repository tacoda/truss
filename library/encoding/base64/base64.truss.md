<!-- source: library/encoding/base64/base64.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
enum Base64Result { Written(UnsignedWord), InvalidInput, InsufficientSpace }

contract Base64 {
    // Standard padded RFC 4648 Base64 over counted byte slices.
    function encode(input: &Slice<UInt8>, output: &mutable Slice<UInt8>) -> Base64Result
        effects { read(input), write(output) }
        ensures match result {
            Written(count) => count <= output.len,
            InvalidInput => false,
            InsufficientSpace => unchanged(output),
        }
        terminates

    // Reject omitted or misplaced padding, nonzero pad bits, and nonalphabet bytes.
    function decode(input: &Slice<UInt8>, output: &mutable Slice<UInt8>) -> Base64Result
        effects { read(input), write(output) }
        ensures match result {
            Written(count) => count <= output.len,
            InvalidInput => unchanged(output),
            InsufficientSpace => unchanged(output),
        }
        terminates
}
```
