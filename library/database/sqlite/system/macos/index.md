<!-- source: library/database/sqlite/system/macos/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Darwin SQLite provider

Use the shared SQL lifecycle with the SQLite library supplied by ARM64 macOS. `:memory:` opens a private database. A nonempty host path with one final NUL opens a database file and creates it if absent. The path buffer can be reused after open. [SQL contract](../../../../../library/database/sql/sql.truss.md)

The driver admits up to 64 parameters, 16 columns, and 4,095 bytes per text or blob cell. A row becomes visible only after the driver has copied its values. NULL, signed integers, and empty byte values remain distinct. Oversized cells, unsupported types, and too many columns reject the step.

The checked provider relies on the audited SQLite handle, copied-binding, and borrowed-span behavior. Live tests check file persistence, in-memory isolation, and exact copy at the byte limit. [File fixture](https://github.com/finiteloop/truss/blob/main/library/database/sqlite/system/macos/tests/file-sql/main.truss) · [Database suite](../../../../../library/database/package.tests.md)
