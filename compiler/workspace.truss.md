<!-- source: compiler/workspace.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
// Copyright Bret Taylor

// Reserve a fully initialized word workspace. Each word becomes live only
// after initialization. The owner stays local to the compilation phase.
function workspace_words(count: UnsignedWord) -> Result<Storage<UnsignedWord>, AllocationError>
    imports Vector = Vec
    effects { host_io }
{
    let mutable words = try Vector.with_capacity<UnsignedWord>(count)
    while words.len < count {
        if initialize_next(words, 0) == false {
            release_storage(words)
            return Error(AllocationError.SizeOverflow)
        }
    }
    Success(words)
}
```
