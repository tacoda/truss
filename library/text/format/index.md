<!-- source: library/text/format/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Counted text formatting

Build a UTF-8 message in a caller-owned buffer. Append UTF-8 bytes, Unicode scalars, or decimal integers and keep the returned byte cursor for the next append. The cursor gives the message extent without relying on a terminator, so embedded NULs are allowed.

## Contract guarantees

Each successful append returns the next cursor within the buffer and preserves the bytes on either side of the written range. A UTF-8 append proves the exact copy, and a scalar append establishes its encoded width. Rejected appends leave the entire destination untouched. In a sequence of appends, each successful write stays committed if a later one fails.

[Contract](../../../library/text/format/text_format.truss.md) · [Native and replay cases](../../../library/text/format/package.tests.md)
