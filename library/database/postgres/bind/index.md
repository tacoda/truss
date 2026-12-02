<!-- source: library/database/postgres/bind/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# PostgreSQL Bind framing

Send binary parameter values separately from the SQL that declares them. This package builds a Bind frame for the unnamed prepared statement and portal, with text-format result columns. A SQL NULL parameter is distinct from a zero-length binary value. The caller supplies the value encodings expected by the statement.

## Contract guarantees

A successful frame has the requested parameter count, fits the whole-frame budget, and contains the supplied parameter block unchanged. Each write preserves its destination suffix. Rejection leaves the destination intact.

The native vectors check complete frame bytes. Proof composition for the fixed framing bytes across the parameter copy remains open. [Contract](../../../../library/database/postgres/bind/postgres_bind.truss.md) · [Tests](../../../../library/database/postgres/bind/package.tests.md)
