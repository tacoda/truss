<!-- source: library/io/reader/tests/interrupted-case/main.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
function main() -> UInt8 effects { host_io } {
    let approved: [UInt8; 3] = [2, 'A', 'B']
    let mutable output: [UInt8; 3] = [165; 3]
    let frame = read_frame(&approved, &mutable output[0..2])
    if frame.complete or frame.status != FrameInterrupted or frame.count != 0 { return 1 }
    if output[0] != 165 or output[1] != 165 or output[2] != 165 { return 2 }
    0
}
```
