<!-- source: library/encoding/varint/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Variable-length integers

Encode 64-bit integers in a compact base-128 representation. The signed format maps nonnegative values to even codes and negative values to odd codes. The reader handles one value at a time, so a message can pack consecutive values without separate delimiters. It distinguishes incomplete input, overflow, and a noncanonical spelling. [Varint format](https://pkg.go.dev/encoding/binary#hdr-Varints)

## Contract guarantees

A successful operation consumes or writes between one and ten bytes within the supplied buffer. A short destination stays untouched. Native vectors check the exact representation and preservation of the output suffix on success. General proofs of those properties remain open.

[Contract](../../../library/encoding/varint/varint.truss.md) · [Native and replay cases](../../../library/encoding/varint/package.tests.md)

```sh
truss test library/encoding/varint
```
