<!-- source: library/network/http/two/hpack/dynamic-table/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HPACK dynamic table

Keep the recently indexed fields that the peer can refer to in this direction of a connection. Index 62 names the newest field. Each entry costs its name and value lengths plus 32 bytes, and the oldest entries are evicted when space runs out. [HPACK dynamic table](https://www.rfc-editor.org/rfc/rfc7541.html#section-2.3)

## Contract guarantees

Successful lookups return bounded name and value spans. The contract identifies the exact positions of the first two entries, and a missing index 62 identifies an empty table. An insertion stores the exact field at the newest entry and preserves storage beyond the live extent. An oversized field clears the live table without writing storage. Resizing also preserves the storage bytes.

Exact positions for older entries and preservation and maximal retention of survivors during overlapping eviction remain open. [Contract](../../../../../../library/network/http/two/hpack/dynamic-table/hpack_dynamic_table.truss.md) · [Package cases](../../../../../../library/network/http/two/hpack/dynamic-table/package.tests.md)
