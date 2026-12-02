<!-- source: library/system/clock/manual/manual_clock.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
record ManualClockState { nanoseconds: UnsignedWord }

contract ManualClock {
    function begin(nanoseconds: UnsignedWord) -> ManualClockState
        ensures result.nanoseconds == nanoseconds
        terminates

    function read(clock: &ManualClockState) -> UnsignedWord effects { read(clock) }
        ensures result == clock.nanoseconds
        terminates

    function advance(clock: &mutable ManualClockState, nanoseconds: UnsignedWord) -> Bool
        effects { read(clock), write(clock) }
        ensures result == (nanoseconds <= 18446744073709551615 - old(clock.nanoseconds))
            and if result {
                to_natural(clock.nanoseconds) == to_natural(old(clock.nanoseconds)) + nanoseconds
            } else { clock.nanoseconds == old(clock.nanoseconds) }
        terminates
}
```
