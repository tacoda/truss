<!-- source: library/io/stream/wait/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Stream waits

Decide whether to retry a stream operation, pause for readiness, or stop. Carry one absolute monotonic deadline across attempts and resample cancellation after each wait or interruption.

## Contract guarantees

Cancellation takes precedence over expiry. If a blocked operation can pause, the returned delay is a positive whole number of milliseconds within both the remaining time and the caller’s cap. A zero cap disables pauses. With less than a millisecond remaining, the policy allows an immediate attempt instead of rounding up.

Use readings from the deadline’s clock. The selected host wait and scheduler determine when the caller wakes. [Contract](../../../../library/io/stream/wait/stream_wait.truss.md) · [Tests](../../../../library/io/stream/wait/package.tests.md)
