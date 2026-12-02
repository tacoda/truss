<!-- source: library/system/cancellation/cancellation.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
record Source { requested: Bool }

contract LocalCancellation {
    function begin() -> Source
        ensures result.requested == false
        terminates

    // Returns true only when this call changes the source.
    function request(source: &mutable Source) -> Bool effects { read(source), write(source) }
        ensures source.requested and result == (old(source.requested) == false)
        terminates

    function poll(view: &Source) -> Bool effects { read(view) }
        ensures result == view.requested
        terminates
}
```
