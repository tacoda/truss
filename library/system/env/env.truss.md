<!-- source: library/system/env/env.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
enum EnvLookup {
    EnvMissing, EnvEmpty, EnvWritten(UInt64), EnvInsufficient(UInt64),
    EnvInvalidName, EnvValueLimit, EnvEntryLimit,
}

contract Env {
    // Names are 1 to 255 non-NUL bytes without '='. Values are counted bytes.
    function lookup(name: &Slice<UInt8>, destination: &mutable Slice<UInt8>) -> EnvLookup
        effects { host_io, read(name), write(destination) }
        ensures match result {
            EnvWritten(count) => count > 0 and count <= 65535 and count <= destination.len,
            EnvInsufficient(required) => required > destination.len and required <= 65535
                and unchanged(destination),
            EnvMissing => unchanged(destination),
            EnvEmpty => unchanged(destination),
            EnvInvalidName => unchanged(destination),
            EnvValueLimit => unchanged(destination),
            EnvEntryLimit => unchanged(destination),
        }
}
```
