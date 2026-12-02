<!-- source: library/network/http/server/dispatch/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/1.x request dispatch

Dispatch buffered HTTP/1.x requests with a complete Content-Length body or no body. Use the streaming request planner for chunked bodies or an interim 100 Continue response. The reply writer supports HEAD using the representation the corresponding GET would send, so the reported length remains meaningful when the body is omitted.

## Contract guarantees

A ready request identifies head, path, and body extents within the available bytes and configured limits. A pending body has a positive deficit and can still fit within the body limit. A rejection identifies an HTTP error. A failed reply write leaves the destination unchanged. [Contract](../../../../../library/network/http/server/dispatch/http_dispatch.truss.md) · [Reactor example](https://github.com/finiteloop/truss/blob/main/library/network/http/server/request-plan/tests/reactor/README.md)
