<!-- source: library/network/http/client/http-one/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP client framing

Parse HTTP/1.x responses independently of the connection that carries them. The framer finds message boundaries across reads, handles informational responses, and supports fixed-length, chunked, and close-delimited bodies. It rejects ambiguous lengths and transfer coding. Applications own transport, deadlines, and content decoding. [Negotiated HTTPS client](../../../../../library/network/http/client/index.md)

## Contract guarantees

The retained-head parser selects the first complete head across reads. It copies exactly the consumed bytes and preserves the existing head prefix and unused storage. For GET and HEAD, equal head views yield equal status and framing for the same method.

Body steps charge consumed payload and framing bytes to separate budgets. The checked chunk step selects the first complete metadata line across reads and leaves a malformed or over-budget payload separator unread. Failed request writes leave their destination unchanged.

Proof fixtures establish equal payload and unread bytes across independent receive schedules for selected response profiles. The corresponding theorem for all live receive histories remains open. [Contract](../../../../../library/network/http/client/http-one/http_client.truss.md) · [Provider proof](../../../../../library/network/http/client/http-one/http-one-client/package.proof/index.md) · [Partition checks](https://github.com/finiteloop/truss/blob/main/library/network/http/client/http-one/tests/metadata-line/check.py) · [Client program](../../../../../examples/http-client/index.md)

```sh
truss test library/network/http/client/http-one --case storage-frames --case response-protocol --case request-writer
```
