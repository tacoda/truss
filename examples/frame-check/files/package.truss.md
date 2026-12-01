<!-- source: programs/frame-check/package.truss (main) -->

```rust
package "frame-check" {
    requires FrameLength from "net/frame-length" version "1.0.0"
    bind FrameLength to provider "net/big-endian-frame-length" version "1.0.0"
}
```
