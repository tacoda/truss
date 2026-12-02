<!-- source: library/network/http/two/hpack/huffman/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HPACK Huffman decoding

Expand compressed strings in HTTP/2 header blocks. The decoder rejects the reserved EOS symbol and illegal final padding. Discard any partial decoded string after a failure. [HPACK string literals](https://www.rfc-editor.org/rfc/rfc7541.html#section-5.2)

## Contract guarantees

The emitted count stays within the destination and accounts for at least five input bits per output octet, including on failure. The count equals the destination capacity on an output-limit result. [Contract](../../../../../../library/network/http/two/hpack/huffman/hpack_huffman.truss.md)

The provider proves that each store writes the octet selected by the trie. Independent tests cover all 256 octet codewords and reserved EOS, and the alphabet case checks every octet in one compressed string. A general proof relating input bits to the complete decoded string remains open. [Package cases](../../../../../../library/network/http/two/hpack/huffman/package.tests.md)
