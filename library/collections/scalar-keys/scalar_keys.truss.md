<!-- source: library/collections/scalar-keys/scalar_keys.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
contract ScalarKeys {
    function equal<Key: Integer>(first: Key, second: Key) -> Bool
        ensures if result { first == second } else { first != second }
        terminates

    function hash<Key: UnsignedInteger>(key: Key) -> UInt64
        ensures result == key
        terminates
}
```
