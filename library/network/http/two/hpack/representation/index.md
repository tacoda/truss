<!-- source: library/network/http/two/hpack/representation/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HPACK header-block instructions

Interpret the structure of a compressed block before resolving indexes or decoding strings. Each instruction references a field, changes the table size, or carries a literal with an indexing policy. [Block decoder](../../../../../../library/network/http/two/hpack/block/index.md) · [HPACK binary format](https://www.rfc-editor.org/rfc/rfc7541.html#section-6)

## Contract guarantees

Successful instructions are tied to their wire tags and stay within the input. An indexed field has a nonzero index. For literals the contract distinguishes an inline name from a name reference and bounds the encoded strings. It ties each reported Huffman flag to the string's length prefix. [Contract](../../../../../../library/network/http/two/hpack/representation/hpack_representation.truss.md)

The provider proves exact length arithmetic through three prefix octets and uses the general integer reader for longer prefixes. [Provider](../../../../../../library/network/http/two/hpack/representation/inline/inline_hpack_representation.truss.md) · [Width cases](https://github.com/finiteloop/truss/blob/main/library/network/http/two/hpack/representation/tests/representations/main.truss)
