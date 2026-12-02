<!-- source: bootstrap/tests/fixtures/radix-fold/hex-parser-client.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
function matches(input: &Slice<UInt8>, expected: UInt64) -> Bool
    imports N = Numbers effects { read(input) }
{
    match N.parse_hex(input) {
        NumberParsed(value) => {
            proof { assert radix_fold(input, 0, input.len, 0, 16, ascii_hex, value) }
            value == expected
        },
        NumberEmpty => false,
        NumberInvalidByte(_) => false,
        NumberOverflow(_) => false,
    }
}

function main() -> UInt8 {
    if matches(&"0aF09", 44809) and matches(&"00FfFfFfFfFfFfFfFf", 18446744073709551615) {
        0
    } else { 1 }
}
```
