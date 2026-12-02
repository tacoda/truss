<!-- source: programs/frame-check/packages/net/big-endian-frame-length/1.0.0/big_endian.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
implementation BigEndian of FrameLength {
    function read(bytes: &Slice<UInt8>) -> Result<UInt16, ParseError> {
        if bytes.len < 2 { return Error(TruncatedHeader) }

        let high = UInt16(bytes[0])
        let low = UInt16(bytes[1])

        proof {
            assert 256 * to_natural(high) + to_natural(low) <= 65535
        }

        Success(high * 256 + low)
    }
}
```
