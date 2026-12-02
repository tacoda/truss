<!-- source: library/network/http/client/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP client

Send a GET or HEAD request and receive the final response. Cleartext uses HTTP/1.1. HTTPS offers HTTP/2 and HTTP/1.1 during authentication, then follows the server’s ALPN selection. A peer that omits ALPN uses HTTP/1.x. TLS verifies the peer’s DNS name or numeric IP address using the system trust policy or an explicit PEM CA bundle.

Use the exchange client to collect the final response head and decoded body or stream output directly. The TCP provider delivers the final head as a unit, keeps the status available if delivery later fails, and can report a decoded body prefix. Each exchange opens and closes its own connection. The TCP provider supports ARM64 macOS. [Client program](../../../../examples/http-client/index.md)

```truss
requires HttpClientExchange from "truss/network/http/client/exchange" version "1.0.0"
bind HttpClientExchange to provider "truss/network/http/client/exchange/tcp" version "1.0.0"
```

## Contract guarantees

The contract limits the reported status to zero or a final HTTP status from 200 through 599. Buffered lengths stay within the supplied destinations.

Exact transfer counts rely on the transport and output providers. The independent peer exercises protocol selection and buffered delivery. Whole-exchange equivalence across arbitrary read and write schedules remains open. [Exchange contract](../../../../library/network/http/client/exchange/http_client_exchange.truss.md) · [Buffered fixture](https://github.com/finiteloop/truss/blob/main/library/network/http/client/exchange/tests/buffered/main.truss)

## Wire drivers

Use `HttpExchange` to write requests and decode HTTP/2 field blocks when driving the connection yourself. The HTTP/2 response decoder retains one HPACK dynamic table across informational responses, the final response, and trailers. Retire a connection after a failed field block. The contract bounds written lengths, initializes the dynamic table empty, and leaves a destination unchanged when the HTTP/2 preface cannot fit. [Wire contract](../../../../library/network/http/client/http_exchange.truss.md) · [Request and field cases](https://github.com/finiteloop/truss/blob/main/library/network/http/client/tests/requests/main.truss)

Use `HttpsClient` when the driver needs an authenticated connection and its negotiated protocol. Finishing the connection transfers stream ownership, even for a failed connection. Transfers report counts bounded by the offer. [Connection contract](../../../../library/network/http/client/https/https.truss.md)
