<!-- source: library/network/http/server/chunked/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Streaming chunked request bodies

Decode a chunked HTTP/1.1 request incrementally. Applications can stream content as it arrives and defer acceptance until the decoder reaches the end of the trailers. Any pipelined request remains available for the next exchange. The provider distinguishes malformed syntax, premature EOF, and exceeded limits. [HTTP chunked coding](https://www.rfc-editor.org/rfc/rfc9112.html#section-7.1)

## Contract guarantees

Consumed bytes stay within the offer, with payload in the leading portion. The body budget is charged for exactly that payload and the framing budget for the other consumed bytes. Retained metadata stays within its capacity and contains no completed line delimiter. [Contract](../../../../../library/network/http/server/chunked/http_chunked_body.truss.md) · [Reactor example](https://github.com/finiteloop/truss/blob/main/library/network/http/server/request-plan/tests/reactor/README.md)
