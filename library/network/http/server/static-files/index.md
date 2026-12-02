<!-- source: library/network/http/server/static-files/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Static file request paths

Resolve an HTTP path beneath a trusted directory. The path parser treats literal slashes as structure and decodes escapes within each component. The provider rejects traversal names and decoded separators. The application retains its root descriptor and chooses how to handle directory indexes. [Rooted filesystem](../../../../../library/io/rooted-files/index.md) · [Response planning](../../../../../library/network/http/server/static-files/response/index.md)

## Contract guarantees

Path selection stops at the first literal query separator, and a directory step advances past the first literal slash. Every returned name has a bounded length and differs from `.` and `..`. Success preserves the destination after the name, and rejection preserves the entire destination.

The provider checks individual decoded octets. The full ordered decoding relation and a character policy over the entire output prefix remain open as public guarantees. [Contract](../../../../../library/network/http/server/static-files/static_path.truss.md)
