<!-- source: library/io/files/local/linux/package.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
package "truss/io/files/local" {
    requires Files from "truss/io/files" version "1.0.0"
    requires Bytes from "truss/memory/bytes" version "1.0.0"
    bind Bytes to provider "truss/memory/bytes/inline" version "1.0.0"
}
```
