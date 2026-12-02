<!-- source: library/system/pipe/system/linux/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# ARM64 Linux Pipe provider

Use the Pipe contract with static ARM64 Linux. Pipe creation makes both ends nonblocking and close-on-exec in one operation. A failed open still returns a closable inert owner. Closing one direction leaves the other available. [Pipe contract](../../../../../library/system/pipe/pipe.truss.md)

A write after the last reader closes returns `WriteFailed(32)`. The linked binding protects the caller from the write’s `SIGPIPE` and restores the original thread mask. It depends on the kernel permitting the signal operations and on the thread receiving no unrelated concurrent `SIGPIPE` during the call. [Provider](../../../../../library/system/pipe/system/linux/linux_pipe.truss.md)
