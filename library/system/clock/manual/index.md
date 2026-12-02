<!-- source: library/system/clock/manual/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Manual monotonic clock

Test deadline behavior using a clock you advance yourself. Each clock starts at a chosen nanosecond and is independent of the host clock.

## Contract guarantees

A read returns the current value. A successful advance adds exactly the supplied interval, and overflow leaves the reading intact. Use readings from the same clock to measure intervals or construct deadlines. [Contract](../../../../library/system/clock/manual/manual_clock.truss.md) · [Deadline arithmetic](../../../../library/system/time/index.md) · [Tests](../../../../library/system/clock/manual/package.tests.md)
