<!-- source: library/database/sqlite/query/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# SQLite queries

Read and write a SQLite database using one prepared statement at a time. Open an in-memory database or provide a counted host path with its final NUL. Bind values before execution to pass data separately from SQL. SQLite copies successful text and blob bindings before returning, so callers can reuse their input buffers. [Linux build and qualification](https://github.com/finiteloop/truss/blob/main/CONTRIBUTING.md#scoped-linux-sqlite-linking)

## Contract guarantees

Preparation transfers the database to a statement owner, and finalization returns it, including after rejected preparation. The provider accepts a single statement covering the supplied SQL. Each step replaces the current row. Column reads distinguish NULL from empty text or blobs and return no byte outside the reported extent.

The source checks cover ownership and bounds, with linked checks for the SQLite calls. The host supplies handle validity, its copied-binding semantics, and the lifetime of each readable row. [Contract](../../../../library/database/sqlite/query/sqlite_query.truss.md) · [Tests](../../../../library/database/sqlite/query/package.tests.md)

```sh
suite=library/database/sqlite/query
truss test "$suite"
truss-bootstrap test "$suite"

fixture="$suite/tests/bind-and-read"
truss build "$fixture"
truss-bootstrap verify "$fixture" --host \
    --image "$fixture/build/aarch64-apple-darwin/sqlite-bind-and-read"
```
