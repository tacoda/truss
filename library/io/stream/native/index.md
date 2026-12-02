<!-- source: library/io/stream/native/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Native stream endpoints

Open a file source, an exclusive file sink, or a nonblocking pipe. A port owns its directions. Close the write direction when input is complete, then drain the read direction to EOF. Check setup status and close the owner even if setup fails.

## Contract guarantees

Every read or write acknowledges at most the offered count and the 4,096-byte per-call limit. A read changes only its acknowledged prefix. EOF, idle, interruption, backpressure, and failure leave the destination intact. An empty offer on a live direction is idle. EOF is observed on a nonempty read.

The native bindings retire a direction even if its close reports a host error. Repeated direction close is harmless, and closing the port consumes it. The checked bindings rely on host descriptor and transfer semantics. Adoption of existing opaque file or pipe handles remains open. [Contract](../../../../library/io/stream/native/native_stream.truss.md) · [File and pipe relay](https://github.com/finiteloop/truss/blob/main/library/io/stream/native/tests/relay/main.truss) · [Counted network fixture](https://github.com/finiteloop/truss/blob/main/library/io/stream/native/tests/network-transport/README.md)
