<!-- source: programs/frame-check/package.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
package "frame-check" {
    requires FrameLength from "net/frame-length" version "1.0.0"
    bind FrameLength to provider "net/big-endian-frame-length" version "1.0.0"
}
```
