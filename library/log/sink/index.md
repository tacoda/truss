<!-- source: library/log/sink/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Standard log streams

Send a complete log record to stdout or stderr. Choose stderr when stdout carries program output. Supply a nonempty record of at most 8,192 bytes ending in LF. Use the structured formatter when the record needs escaping. [Structured logging](../../../library/log/structured/index.md)

## Contract guarantees

A delivered result accounts for the full record. If the host fails after accepting part of it, the result counts the accepted prefix. Use that count when deciding what to retry. Separate processes can interleave writes, and a closed pipe can trigger the process’s default signal behavior. The host must supply the counted write semantics and return control. [Contract](../../../library/log/sink/log_sink.truss.md) · [Files writes](../../../library/io/files/files.truss.md)

```sh
truss test library/log/sink
sh library/log/sink/check.sh /path/to/bootstrap/log-delivery /path/to/self-hosted/log-delivery
```
