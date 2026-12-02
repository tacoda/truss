<!-- source: library/hash/crc32/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# CRC-32 and CRC-32C

Compute a rolling 32-bit checksum over bytes. Use IEEE CRC-32 for gzip and ZIP, or Castagnoli for CRC-32C. Start at zero and carry the returned checksum between chunks, keeping the polynomial fixed.

## Contract guarantees

An empty chunk leaves the checksum unchanged. For either named update, the same starting checksum and the same input bytes give the same result.

A checked fixture uses the shipping fold to prove that splitting input at any ordered, in-range cuts, including empty chunks, gives the same checksum as one pass. Exposing that result as a public contract and proving general correspondence with the polynomial definition remain open.

[Contract](../../../library/hash/crc32/crc32.truss.md) · [Partition fixture](https://github.com/finiteloop/truss/blob/main/library/hash/crc32/tests/partition/main.truss) · [Native and replay cases](../../../library/hash/crc32/package.tests.md)

```sh
truss test library/hash/crc32
```

On arm64 macOS, run `sh library/hash/crc32/check-partition.sh truss-bootstrap truss` for the partition check.
