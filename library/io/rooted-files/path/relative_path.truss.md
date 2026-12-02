<!-- source: library/io/rooted-files/path/relative_path.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
enum Component {
    Leaf(UnsignedWord),
    Directory(UnsignedWord, UnsignedWord),
    InvalidComponent,
}

contract RelativePath {
    model predicate component_bytes(input: &Slice<UInt8>, end: UnsignedWord) {
        end > 0 and end <= input.len
            and forall(index, end, input[index] != 0)
            and forall(index, end, input[index] != '/')
            and (if end == 1 { input[0] != '.' } else { true })
            and (if end == 2 { input[0] != '.' or input[1] != '.' } else { true })
    }

    // Resume with the suffix beginning at a Directory result's next offset.
    // Accepted components are counted host bytes, before any host access.
    function component(input: &Slice<UInt8>, maximum: UnsignedWord) -> Component
        effects { read(input) }
        ensures match result {
            Leaf(end) => end == input.len and component_bytes(input, end) and end <= maximum,
            Directory(end, next) => end < input.len and input[end] == '/' and next == end + 1 and next < input.len
                and component_bytes(input, end) and end <= maximum,
            InvalidComponent => true,
        }
        terminates
}
```
