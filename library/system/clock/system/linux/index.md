<!-- source: library/system/clock/system/linux/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# ARM64 Linux clocks

Use monotonic nanoseconds to measure elapsed time and Unix seconds to timestamp events. Compare monotonic readings from the same clock. Realtime can move backward. [Clock contract](../../../../../library/system/clock/clock.truss.md)

The linked binding checks the timespec and conversion bounds and reports an unavailable clock on syscall failure, invalid readings, or overflow. Linux supplies the clock values and initializes the timespec on success. The ARM64 native fixture checks both clocks, and the independent ELF verifier checks the linked calls. [Provider](../../../../../library/system/clock/system/linux/linux_clock.truss.md)
