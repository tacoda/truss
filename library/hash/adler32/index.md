<!-- source: library/hash/adler32/README.md (main) -->

# Adler-32

Compute the Adler-32 checksum used by zlib. Start with checksum `1` and pass the returned value to the next update when input arrives in chunks. [Adler-32 definition](https://www.rfc-editor.org/rfc/rfc1950.html#section-2.2)

## Contract guarantees

An empty chunk leaves the checksum unchanged. Updates read the supplied bytes and terminate. Native tests check exact values against independently generated zlib vectors, including a split input.

[Contract](../../../library/hash/adler32/adler32.truss.md) · [Native and replay cases](../../../library/hash/adler32/package.tests.md)

```sh
truss test library/hash/adler32
```
