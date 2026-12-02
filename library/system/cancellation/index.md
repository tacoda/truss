<!-- source: library/system/cancellation/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Local cancellation

Give sequential work a shared cancellation decision. The owner requests cancellation, and callers can borrow the source to check the current flag. A copied source is an independent snapshot.

## Contract guarantees

A source starts clear. The first request changes it to requested and returns true. Later requests return false. Each poll reports the flag as it is at the time of the call. Wakeup and coordination across concurrent tasks require separate synchronization. [Contract](../../../library/system/cancellation/cancellation.truss.md) · [Tests](../../../library/system/cancellation/package.tests.md)
