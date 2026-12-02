<!-- source: library/testing/http/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Scripted HTTP/1.x exchanges

Exercise an HTTP/1.x handler without a socket. The scripted driver uses the same framing and admission rules as the socket-facing handler. It handles fixed-length bodies and identifies chunked requests for a streaming handler. [HTTP framing](../../../library/network/http/index.md) · [Request planner](../../../library/network/http/server/request-plan/index.md)

## Contract guarantees

A ready request identifies the path and body within the supplied bytes and request limits. Its body end identifies the start of any following request. Pending input requires an open stream, and truncation requires EOF.

A successful write publishes the exact staged head followed by the exact body when permitted. HEAD, 204, and 304 responses publish only the head. Success preserves the unused suffix, and failure preserves the entire destination.

[Contract](../../../library/testing/http/http_test.truss.md) · [Handler example](https://github.com/finiteloop/truss/blob/main/library/testing/http/tests/handler/main.truss)

```sh
truss test library/testing/http
```
