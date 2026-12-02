<!-- source: bootstrap/tests/fixtures/threshold-scan/main.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
function first_hot(readings: &Slice<UInt16>, limit: UInt16) -> UnsignedWord
    effects { read(readings) }
    ensures result <= readings.len
        and forall(k, result, readings[k] <= limit)
        and (if result < readings.len { readings[result] > limit } else { true })
    terminates
{
    let mutable i: UnsignedWord = 0
    while i < readings.len
        invariant i <= readings.len
            and forall(k, i, readings[k] <= limit)
        decreases to_natural(readings.len) - to_natural(i)
    {
        if readings[i] > limit { return i }
        i = i + 1
    }
    i
}

function main() -> UInt8 {
    let sample: [UInt16; 4] = [18, 21, 25, 19]
    if first_hot(&sample, 21) == 2
        and first_hot(&sample, 25) == 4
        and first_hot(&sample[0..0], 0) == 0
    { 0 } else { 1 }
}
```
