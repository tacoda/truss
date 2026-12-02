<!-- source: library/network/http/server/request-plan/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP request admission

Apply HTTP/1.x admission policy before routing or reading the request body. The planner interprets a complete head and determines body framing, expectations, and connection reuse. Applications own routing, transport, and body delivery. [Negotiated HTTP server](../../../../../library/network/http/server/index.md)

## Contract guarantees

Admission proves that the target and path lie within the request head and the body budget stays within the configured limit. Chunked requests begin with the full body budget. An oversized head yields 431. Every rejection bars connection reuse and body consumption. [Contract](../../../../../library/network/http/server/request-plan/http_server.truss.md) · [HTTP framing](../../../../../library/network/http/index.md) · [Body accounting](../../../../../library/network/http/message/index.md) · [Reactor example](https://github.com/finiteloop/truss/blob/main/library/network/http/server/request-plan/tests/reactor/README.md)
