<!-- source: library/network/unix-socket/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Unix pathname stream sockets

Connect local processes through a stream socket with a filesystem path. Use an absolute path of at most 103 bytes in a stable directory. Closing a listener leaves the entry in place, so the caller owns pathname cleanup. [Rooted removal](../../../library/io/rooted-files/index.md)

## Contract guarantees

Accept, connect, and transfer calls use a caller-supplied monotonic deadline. A successful receive publishes a bounded prefix and preserves the suffix. EOF, timeout, and failure leave the destination untouched. Write shutdown leaves the stream available for reads and close.

A reactor owns the listener and up to two accepted streams. The provider checks a readiness token’s slot and generation before using a stream, and retirement invalidates the token before attempting descriptor close. The linked checks depend on kernel pathname, descriptor, readiness, and transfer semantics. [Public contract](../../../library/network/unix-socket/unix_socket.truss.md) · [Darwin and Linux checks](../../../library/network/unix-socket/check.sh.md)
