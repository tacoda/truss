<!-- source: library/network/http/two/hpack/block/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HPACK block decoding

Header compression depends on the preceding blocks in one direction of the connection. Decode blocks in wire order with a shared dynamic table, then pass the resulting fields to HTTP validation. [Field-block assembly](../../../../../../library/network/http/two/server/field-block/index.md)

## Contract guarantees

A decoded field occupies a bounded extent and carries the wire's never-indexed marker. A retained insertion puts the exact decoded field at the newest table entry. Failed instructions preserve the table and decoder state. They can leave a partial field in the output. A table size update is accepted only before any fields, and at most twice per block.

The source-aware decoder proves that reported raw literal ranges match the decoded bytes and that a reported fully indexed dynamic range matches the complete field. Byte provenance for static references, indexed literal names, and Huffman strings remains open. [Contract](../../../../../../library/network/http/two/hpack/block/hpack_block.truss.md) · [Package cases](../../../../../../library/network/http/two/hpack/block/package.tests.md)
