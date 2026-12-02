<!-- source: library/compress/gzip/reader/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Incremental gzip reader

Decode a gzip member from fragments without keeping the full compressed input in memory. Output arrives before the checksum and size can be checked. Keep it provisional until the reader verifies the member’s trailer.

## Contract guarantees

Each provisional result gives bounded input and output counts. A verified result consumes exactly the eight-byte trailer. Commit provisional output only after verification and discard it on rejection or truncation. EOF while the reader needs more input is truncation.

Keep the decoder and its history and Huffman tables together between calls, and retain unconsumed input. A rejection retires the member until reset. [Public contract and workspace requirements](../../../../library/compress/gzip/reader/reader.truss.md) · [Native and replay cases](../../../../library/compress/gzip/reader/package.tests.md)
