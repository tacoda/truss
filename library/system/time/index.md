<!-- source: library/system/time/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Monotonic time and deadlines

Compute elapsed time and carry an absolute deadline across operations. Give each operation the same deadline so that retries still use the original time budget. All readings must come from the same monotonic clock.

## Contract guarantees

Deadline construction reports overflow instead of wrapping. An elapsed-time calculation rejects reversed readings. Valid results give the exact sum or difference. Remaining time is zero at and after the deadline, and expiry includes equality. Clock readings and wakeup behavior come from the selected host provider. [Contract](../../../library/system/time/time.truss.md) · [Tests](../../../library/system/time/package.tests.md)
