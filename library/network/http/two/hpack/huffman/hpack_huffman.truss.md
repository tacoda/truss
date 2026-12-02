<!-- source: library/network/http/two/hpack/huffman/hpack_huffman.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
enum HuffmanResult {
    HuffmanDecoded(UnsignedWord), HuffmanMalformed(UnsignedWord), HuffmanOutputLimit(UnsignedWord),
}

contract HpackHuffman {
    // Decode the encoded octets of one HPACK string. Only HuffmanDecoded
    // publishes a complete string. Every outcome counts the emitted prefix.
    function decode(input: &Slice<UInt8>, output: &mutable Slice<UInt8>) -> HuffmanResult
        effects { read(input), write(output) }
        ensures match result {
            HuffmanDecoded(count) => count <= output.len and 5 * to_natural(count) <= 8 * to_natural(input.len),
            HuffmanMalformed(count) => count <= output.len and 5 * to_natural(count) <= 8 * to_natural(input.len),
            HuffmanOutputLimit(count) => count == output.len and 5 * to_natural(count) <= 8 * to_natural(input.len),
        }
        terminates
}
```
