<!-- source: library/network/http/two/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 frame headers

HTTP/2 interleaves streams on a single connection. The frame header identifies the stream and bounds the payload so a receiver can separate adjacent frames before handling stream or connection state. [Connection startup](../../../../library/network/http/two/preface/index.md) · [Header compression](../../../../library/network/http/two/hpack/index.md) · [HTTP/2 framing](https://www.rfc-editor.org/rfc/rfc9113.html#section-4)

## Contract guarantees

Every returned header matches the wire length, type, flags, and 31-bit stream ID. Frame inspection distinguishes a short header, a short payload, and a payload over the limit. A complete frame ends exactly where its declared length says it does.

Writing an in-range header changes only the header extent and clears the reserved bit. Rejection preserves the destination. The control-frame check covers the stateless length and stream rules for PRIORITY, RST_STREAM, PING, GOAWAY, and WINDOW_UPDATE. [Contract](../../../../library/network/http/two/http_two.truss.md) · [Live fixture](https://github.com/finiteloop/truss/blob/main/library/network/http/two/tests/reactor/README.md)
