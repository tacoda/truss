<!-- source: library/collections/deque/tests/forged-count/main.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
function main() -> UInt8 imports D = Deque {
    let mutable cells: [UInt64; 3] = [1, 2, 3]
    let mutable cursor = D.DequeCursor { head: 0, count: 4 }
    let inserted = D.push_back(&mutable cursor, &mutable cells, 7)
    proof { assert inserted }
    0
}
```
