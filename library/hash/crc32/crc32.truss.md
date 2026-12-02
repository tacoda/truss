<!-- source: library/hash/crc32/crc32.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
enum Crc32Polynomial { Crc32Ieee, Crc32Castagnoli }

contract Crc32 {
    // The checksum of an empty prefix is zero. Continue with the previously
    // returned checksum when the next chunk arrives.
    function update(previous: UInt32, input: &Slice<UInt8>, polynomial: Crc32Polynomial) -> UInt32
        effects { read(input) }
        ensures if input.len == 0 { result == previous } else { true }
        terminates

    // Equal input bytes and an equal preceding checksum give the same result.
    function update_ieee(previous: UInt32, input: &Slice<UInt8>) -> UInt32
        effects { read(input) }
        ensures if input.len == 0 { result == previous } else { true }
        terminates
        deterministic_bytes

    function update_castagnoli(previous: UInt32, input: &Slice<UInt8>) -> UInt32
        effects { read(input) }
        ensures if input.len == 0 { result == previous } else { true }
        terminates
        deterministic_bytes
}
```
