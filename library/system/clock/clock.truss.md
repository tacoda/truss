<!-- source: library/system/clock/clock.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
enum ClockReading { Reading(UnsignedWord), ClockUnavailable }

contract Clock {
    // The epoch is unspecified. Subtract readings from the same clock
    // to measure elapsed time. Consecutive readings can be equal.
    function monotonic_nanoseconds() -> ClockReading effects { host_io }

    // Seconds since 1970-01-01 00:00:00 UTC, excluding leap seconds.
    // Wall time can move backwards. Times before the epoch are unavailable.
    function unix_seconds() -> ClockReading effects { host_io }
}
```
