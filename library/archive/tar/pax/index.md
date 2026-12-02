<!-- source: library/archive/tar/pax/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Local PAX metadata

Read tar members with a local PAX header that overrides the ustar path or size. The profile supports one local header per regular file or directory. Duplicate overrides, global headers, and sparse or link extensions are rejected. [PAX extended header format](https://man.freebsd.org/cgi/man.cgi?manpath=Rocky+8.10&query=pax&sektion=1p)

## Contract guarantees

A reader can identify the effective name and the member’s body and padding extents from a bounded prefix, before the complete body is available. A request for more prefix bytes always advances and never exceeds 17,920 bytes. A complete-member result additionally guarantees that its body and padding fit in the offered archive view.

For a plain ustar name, join the nonempty prefix and name with a slash. An effective PAX name is a single counted span. Apply the archive path policy before using either form as a filesystem path. [Public contract](../../../../library/archive/tar/pax/pax_tar.truss.md) · [Archive path policy](../../../../library/archive/path/index.md) · [Native and replay cases](../../../../library/archive/tar/pax/package.tests.md)
