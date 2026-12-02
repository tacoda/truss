<!-- source: library/system/clock/system/linux/linux_clock.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
implementation LinuxClock of Clock {
    // The checked binding reserves selector 6 for monotonic nanoseconds.
    // ELF resolves it to Linux CLOCK_MONOTONIC.
    const MONOTONIC_SELECTOR: UInt32 = 6
    const NEGATIVE_SECONDS: UnsignedWord = 9223372036854775808

    external function host_monotonic(selector: UInt32) -> UnsignedWord
        effects { host_io } = "monotonic_clock";
    external function host_realtime() -> UnsignedWord effects { host_io } = "wall_clock_seconds";

    function monotonic_nanoseconds() -> ClockReading {
        let now = host_monotonic(MONOTONIC_SELECTOR)
        if now == 0 { return ClockUnavailable }
        Reading(now)
    }

    function unix_seconds() -> ClockReading {
        let now = host_realtime()
        if now >= NEGATIVE_SECONDS { return ClockUnavailable }
        Reading(now)
    }
}
```
