<!-- source: library/compress/zlib/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Zlib streams

Read a zlib stream or write one using stored DEFLATE. The reader uses the history limit declared by the stream and checks the Adler-32 trailer. Use the incremental reader if the stream needs a preset dictionary. [Zlib format](https://www.rfc-editor.org/rfc/rfc1950.html#section-2.2) · [Incremental reader](../../../library/compress/zlib/reader/index.md)

## Contract guarantees

Success reports bounded input and output extents for one stream and leaves trailing input for the caller. A dictionary request leaves the destination untouched. Other failures can leave provisional output, including when the checksum fails.

The stored encoder gives an exact size from the input length, block count, and framing overhead. A short destination remains unchanged. [Public contract](../../../library/compress/zlib/zlib.truss.md) · [Native cases](../../../library/compress/zlib/package.tests.md)
