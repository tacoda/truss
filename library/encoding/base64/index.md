<!-- source: library/encoding/base64/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Base64

Turn binary data into ASCII using the standard Base64 alphabet and padding. Decoding accepts canonical groups, including empty input, and rejects whitespace, incorrect padding, and nonzero pad bits. [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html#section-4)

## Contract guarantees

Successful calls return a byte count bounded by the destination. Malformed input or insufficient space leaves the destination untouched. The published contract leaves the full successful byte sequence open. The native suite checks the bytes against standard vectors.

[Contract](../../../library/encoding/base64/base64.truss.md) · [Native and replay cases](../../../library/encoding/base64/package.tests.md)

```sh
suite=library/encoding/base64
truss test "$suite"
truss-bootstrap test "$suite"
```
