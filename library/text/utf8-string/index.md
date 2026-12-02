<!-- source: library/text/utf8-string/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Owned UTF-8 strings

Keep UTF-8 text in an owned value independent of its input buffer. Read scalars or copy ranges by byte offset. Copies start and end at scalar boundaries. Equality compares the encoded bytes, so canonically equivalent spellings can remain distinct.

## Contract guarantees

Construction establishes the byte length of the new owner. A failed or empty append returns the original text. Scalar iteration returns a valid scalar and advances one to four bytes on success. A rejected range copy leaves the destination untouched.

Provider proofs cover complete packed words and preservation across an append boundary. Native cases check exact readback. A public theorem connecting every byte of the owner to its construction and append inputs remains open.

[Contract](../../../library/text/utf8-string/utf8_string.truss.md) · [Owned text example](https://github.com/finiteloop/truss/blob/main/library/text/utf8-string/tests/owned-text/main.truss) · [Whole-input round trip](https://github.com/finiteloop/truss/blob/main/library/encoding/utf8/tests/whole-input/main.truss)
