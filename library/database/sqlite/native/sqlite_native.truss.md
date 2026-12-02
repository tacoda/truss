<!-- source: library/database/sqlite/native/sqlite_native.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
contract SqliteNative {
    opaque resource type Database
    opaque resource type Statement

    // A returned database still needs close when the open failed.
    function open_memory() -> Database effects { host_io }
    function database_ready(database: &Database) -> Bool effects { read(database) }
        terminates

    // Prepare one statement from the whole byte view. Every outcome returns
    // a statement owner carrying the database. Finalize returns the database.
    function prepare_one(database: Database, sql: &Slice<UInt8>) -> Statement
        effects { host_io, read(sql) }
    function statement_ready(statement: &Statement) -> Bool effects { read(statement) }
        terminates

    // A completed finalize consumes a live statement even on backend error.
    function finalize(statement: Statement) -> Database effects { host_io }
    function finalize_status(database: &Database) -> UInt32 effects { read(database) }
        terminates

    function close(database: Database) -> Bool effects { host_io }
}
```
