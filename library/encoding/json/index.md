<!-- source: library/encoding/json/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# JSON

Validate a complete JSON value, iterate over its tokens, or write exact JSON spellings into a caller-owned buffer. Tokens reference the original bytes. Number spelling and repeated object keys are preserved so the application can decide how to interpret them. The size of the caller's scratch slice sets the nesting limit. [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html)

```truss
function is_json(input: &Slice<UInt8>) -> Bool imports J = Json effects { read(input) } {
    let mutable stack: [UInt8; 32] = [0; 32]
    J.validate(input, &mutable stack).valid
}
```

## Contract guarantees

An accepted token has a bounded span in the original input and advances the cursor. A terminal event leaves the cursor and stack intact. The completed-document history proves that the root closed and that only JSON whitespace follows it. Number scanners expose the exact spans of their digit runs and can identify an offending or required digit by its input offset.

The scalar reader establishes the exact Unicode value and next byte offset of recognized UTF-8 and escape spellings, including surrogate pairs. The scalar writer proves its exact spelling and preserves the unused destination suffix. Successful number and document writes preserve the original input spelling byte for byte. A failed write leaves the destination untouched.

[Contract](../../../library/encoding/json/json.truss.md) · [Document history examples](https://github.com/finiteloop/truss/blob/main/library/encoding/json/tests/document-history/main.truss) · [Number grammar cases](https://github.com/finiteloop/truss/blob/main/library/encoding/json/tests/number-byte-grammar/main.truss) · [Scalar round trips](https://github.com/finiteloop/truss/blob/main/library/encoding/json/tests/public-scalar-roundtrip/main.truss) · [Reference and mutation fixtures](https://github.com/finiteloop/truss/blob/main/library/encoding/json/tests/check.py)

```sh
truss test library/encoding/json
```
