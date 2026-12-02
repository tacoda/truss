<!-- source: library/crypto/sha256/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# SHA-256

SHA-256 turns a message into a 32-byte digest. A file hashes to the same value whether you read it all at once or a chunk at a time. While a stream is still open, you can take a digest of the bytes received so far and then keep adding to it.

## Contract guarantees

The one-shot contract guarantees the exact SHA-256 digest of the bytes you pass in. The owned streaming API gives the same guarantee through a proof history that tracks the bytes accepted, in order. That history exists only during verification.

If you’re writing a file format, you can prove that the digest in its trailer covers the payload bytes you intended. You can also prove that two digests computed for the same byte range agree.

A rejected update leaves the owned stream intact. A short destination is left untouched. On success, the one-shot and owned streaming calls write only the 32 digest bytes and preserve any bytes after them.

[Public contract](../../../library/crypto/sha256/sha256.truss.md) · [Streaming example](https://github.com/finiteloop/truss/blob/main/library/crypto/sha256/tests/erased-stream/main.truss) · [Checked definition](../../../library/crypto/sha256-definition/inline/inline_sha256_definition.truss.md) · [Provider proof](../../../library/crypto/sha256/inline/package.proof/index.md) · [Native and replay cases](../../../library/crypto/sha256/package.tests.md)
