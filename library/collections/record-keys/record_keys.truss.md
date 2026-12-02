<!-- source: library/collections/record-keys/record_keys.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
record RecordKey { domain: UInt32, code: UInt32 }

contract RecordKeys {
    function identity(key: RecordKey) -> UInt64
        ensures result == 4294967296 * key.domain + key.code
        terminates

    function equal(first: RecordKey, second: RecordKey) -> Bool
        ensures if result {
            first.domain == second.domain and first.code == second.code
        } else { first.domain != second.domain or first.code != second.code }
        terminates

    function hash(key: RecordKey) -> UInt64
        ensures result == 4294967296 * key.domain + key.code
        terminates
}
```
