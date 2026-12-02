<!-- source: library/database/postgres/query/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# PostgreSQL extended-query frames

Prepare SQL and drive execution on PostgreSQL’s unnamed statement and portal. Keep parameter values in a separate Bind frame. An Execute row limit lets the server suspend a portal instead of returning all its rows in one turn. [Bind framing](../../../../library/database/postgres/bind/index.md)

## Contract guarantees

Each successful write reports the frame extent within the caller’s budget and preserves the destination suffix. A zero result leaves the entire destination intact. Parse copies the exact NUL-free SQL bytes, and Execute encodes the exact row limit.

Complete Parse frames, including the ordered parameter type list, are covered by native vectors and per-word proofs. [Contract](../../../../library/database/postgres/query/postgres_query.truss.md) · [Tests](../../../../library/database/postgres/query/package.tests.md)
