<!-- source: library/compress/deflate/fixed/writer/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Incremental fixed-Huffman DEFLATE writer

Compress input that arrives in pieces and write the result to a sink that may accept only part of an offer. The writer emits raw DEFLATE. Choose a container writer when the receiver also needs a header and a checksum. [Gzip and zlib container writer](../../../../../library/compress/deflate/fixed/container-writer/index.md)

## Contract guarantees

A successful stage reports the exact input prefix it accepted. Keep the pending output buffer with its cursor until the sink has acknowledged all its bytes. A short write advances the cursor by exactly the acknowledged count. A retry retains the pending bytes and partially packed state.

Staging while output is pending preserves the buffers and state. An insufficient output window leaves the pending output and cursor unchanged. Completion means the final bytes have been staged and acknowledged. The cursor guarantee assumes the sink reports the exact prefix it accepted. [Public contract](../../../../../library/compress/deflate/fixed/writer/deflate_fixed_writer.truss.md)
