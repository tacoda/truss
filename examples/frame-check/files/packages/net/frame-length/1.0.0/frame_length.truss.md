<!-- source: programs/frame-check/packages/net/frame-length/1.0.0/frame_length.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
contract FrameLength {
    enum ParseError { TruncatedHeader }

    function read(bytes: &Slice<UInt8>) -> Result<UInt16, ParseError>
        effects { read(bytes) }
        ensures if bytes.len < 2 {
            result == Error(TruncatedHeader)
        } else {
            match result {
                Success(length) => to_natural(length)
                    == 256 * to_natural(bytes[0]) + to_natural(bytes[1]),
                Error(_) => false,
            }
        }
        terminates
}
```
