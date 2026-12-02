<!-- source: programs/frame-check/packages/net/alternate-frame-length/1.0.0/alternate.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
implementation Alternate of FrameLength {
    function read(bytes: &Slice<UInt8>) -> Result<UInt16, ParseError> {
        if bytes.len < 2 { return Error(TruncatedHeader) }
        let low = UInt16(bytes[1])
        let high = UInt16(bytes[0])
        proof { assert to_natural(low) + 256 * to_natural(high) <= 65535 }
        Success(low + 256 * high)
    }
}
```
