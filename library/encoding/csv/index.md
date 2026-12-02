<!-- source: library/encoding/csv/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# CSV fields and record boundaries

Read and write CSV as bytes. Quoted fields can contain commas, doubled quotes, and newlines. The reader accepts CRLF and LF, including a final record without a newline. A blank line contains one empty field, and a trailing comma adds an empty last field. The application chooses how to interpret field bytes and how many fields to allow. [CSV conventions](https://www.rfc-editor.org/rfc/rfc4180.html#section-2)

## Contract guarantees

A completed field is returned as a bounded span with its next cursor and separator information. An incomplete offer can be retried with more bytes, or classified against EOF. Each decoding step turns a doubled quote into one quote and otherwise returns the exact next byte.

The writer keeps a doubled quote together, so a two-byte offer guarantees progress on nonempty input. A complete closing quote and separator fit in one write, and a short offer for that closing marker leaves the destination unchanged. Complete-field byte correspondence remains an open proof obligation.

[Contract](../../../library/encoding/csv/csv.truss.md) · [Counted stream adapter](../../../library/encoding/csv/stream/index.md) · [Native and replay cases](../../../library/encoding/csv/package.tests.md)

```sh
truss test library/encoding/csv
```
