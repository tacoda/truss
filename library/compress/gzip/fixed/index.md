<!-- source: library/compress/gzip/fixed/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Fixed-Huffman gzip encoding

Compress a complete input into one deterministic gzip member. Use this encoder when gzip framing is required and stored blocks would leave the payload uncompressed. [Stored gzip and decoding](../../../../library/compress/gzip/index.md)

## Contract guarantees

Success reports the size of the complete member and establishes its canonical header. The destination needs room for the compressed stream plus 18 bytes of framing. A short destination or insufficient compression scratch leaves the destination untouched.

The provider writes the CRC-32 and original size in the trailer. Independent decoding checks the packed result. [Public contract](../../../../library/compress/gzip/fixed/gzip_fixed.truss.md) · [Native cases](../../../../library/compress/gzip/fixed/package.tests.md)
