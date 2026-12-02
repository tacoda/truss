<!-- source: library/system/process-workers/system/linux/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# ARM64 Linux process workers

Run workers as copied processes from a single-threaded supervisor. Call `begin` once before forking to block SIGINT and SIGTERM in the supervisor and workers. A worker decides how to wind down when it observes a selected pending signal. Open descriptors belong to each process separately after the fork.

The supervisor owns each positive child PID until reaping it and must be its only reaper. It can poll the exact child or close the pool to request termination. Close gives workers a bounded grace period before forcing and reaping any remaining children. The kernel supplies process, signal, and wait semantics. Scheduling determines how much of that period each worker can use. [Contract](../../../../../library/system/process-workers/process_workers.truss.md) · [Provider](../../../../../library/system/process-workers/system/linux/linux_process_workers.truss.md)
