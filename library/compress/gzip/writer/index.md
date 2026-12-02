<!-- source: library/compress/gzip/writer/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Incremental gzip writer

Write one gzip member to a sink that can accept short writes. The writer uses stored DEFLATE blocks, so it can frame input as it arrives without holding the complete message.

## Contract guarantees

Staging reports the exact input prefix accepted. Keep the staged bytes stable until the sink has acknowledged them. A valid report advances the cursor by the exact acknowledged count. A retry preserves the pending bytes and cursor, and an out-of-range acknowledgement is rejected.

The contract tracks the accepted size modulo 2³². Completion requires the trailer and all earlier output to be acknowledged. The transfer guarantee depends on the sink reporting the prefix it actually accepted. [Public contract](../../../../library/compress/gzip/writer/gzip_writer.truss.md) · [Counted transfers](../../../../library/io/stream/index.md) · [Linux check](../../../../library/compress/gzip/writer/check-linux.sh.md)
