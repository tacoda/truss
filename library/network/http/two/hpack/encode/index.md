<!-- source: library/network/http/two/hpack/encode/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HPACK field encoding

Build outbound header blocks from fixed-table references and never-indexed literals. Literals send the original field bytes without Huffman coding or adding entries to the dynamic table. The HTTP layer validates field semantics and chooses the block and frame budgets. [HPACK field representations](https://www.rfc-editor.org/rfc/rfc7541.html#section-6)

## Contract guarantees

A literal has a nonempty name, a name and value of at most 16,384 bytes each, and the never-indexed tag. The exact operation also proves the written size, name and value positions, and preservation of the unused suffix. A static reference emits exactly one byte for a valid index and preserves the suffix. Rejection preserves the whole destination. [Contract](../../../../../../library/network/http/two/hpack/encode/hpack_encode.truss.md)

The Truss round-trip fixture composes the encoder's byte guarantees with matching decoder source ranges. Native cases include the length-prefix boundaries and maximum-size fields. A public theorem that every successful literal encoding decodes under compatible limits remains open. [Round-trip fixture](https://github.com/finiteloop/truss/blob/main/library/network/http/two/hpack/encode/tests/fields/main.truss)
