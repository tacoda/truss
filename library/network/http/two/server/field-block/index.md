<!-- source: library/network/http/two/server/field-block/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 server field blocks

Assemble the compressed fields of a request before decoding them. While a block is open, its CONTINUATION frames must arrive in order and without interruption. A priority stream error is deferred until the decoder can update the connection's HPACK state. [HPACK block decoding](../../../../../../library/network/http/two/hpack/block/index.md)

## Contract guarantees

Only CONTINUATION on the same stream advances a pending block. The contract proves exact placement of each appended fragment, preservation of the previous bytes and unused suffix, and retention of the opening frame's END_STREAM flag and any recorded priority error. Unrelated and rejected frames preserve storage. [Contract](../../../../../../library/network/http/two/server/field-block/server_field_block.truss.md) · [Live fixture](https://github.com/finiteloop/truss/blob/main/library/network/http/two/tests/reactor/README.md)
