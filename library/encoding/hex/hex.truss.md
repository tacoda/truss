<!-- source: library/encoding/hex/hex.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
enum HexResult { HexWritten(UnsignedWord), HexOddLength, HexInvalidDigit(UnsignedWord), HexNoSpace }

contract Hex {
    function encode(input: &Slice<UInt8>, output: &mutable Slice<UInt8>) -> HexResult
        effects { read(input), write(output) }
        ensures match result {
            HexWritten(count) => to_natural(count) == 2 * to_natural(input.len) and count <= output.len,
            HexOddLength => false,
            HexInvalidDigit(_) => false,
            HexNoSpace => unchanged(output) and 2 * to_natural(input.len) > to_natural(output.len),
        }
        terminates

    function decode(input: &Slice<UInt8>, output: &mutable Slice<UInt8>) -> HexResult
        effects { read(input), write(output) }
        ensures match result {
            HexWritten(count) => to_natural(input.len) == 2 * to_natural(count) and count <= output.len,
            HexOddLength => unchanged(output),
            HexInvalidDigit(at) => at < input.len and unchanged(output),
            HexNoSpace => unchanged(output) and to_natural(input.len) > 2 * to_natural(output.len),
        }
        terminates
}
```
