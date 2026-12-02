<!-- source: library/network/tls-stream/credentials/credentials.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
const TLS_CREDENTIAL_FILE_LIMIT: UnsignedWord = 65536

enum TlsCredentialRead { CredentialLoaded(UnsignedWord), CredentialInvalidPath, CredentialEmpty,
    CredentialTooLarge, CredentialUnavailable }

contract TlsCredentials {
    // Read a nonempty regular file at a counted path. The caller supplies
    // storage for the credentials and controls how long it keeps them.
    function load(path: &Slice<UInt8>, output: &mutable Slice<UInt8>) -> TlsCredentialRead
        effects { host_io, read(path), write(output) }
        ensures match result {
            CredentialLoaded(count) => count > 0 and count <= output.len and count <= TLS_CREDENTIAL_FILE_LIMIT
                and same_bytes(output, count, old(output), count, output.len - count),
            CredentialInvalidPath => unchanged(output),
            CredentialEmpty => unchanged(output),
            CredentialTooLarge => unchanged(output),
            CredentialUnavailable => unchanged(output),
        }
}
```
