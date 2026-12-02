<!-- source: library/collections/byte-map/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Byte map

Associate arbitrary byte strings with unsigned 64-bit values. Keys can contain NULs or any other byte. The table keeps its own copy of each inserted key.

## Contract guarantees

Lookup returns the first exact match in the supplied rows or proves that none of them represents the key. Insertion appends the exact spelling of an absent key. Replacement returns the prior value and preserves the rest of the table. A failed insertion returns both original allocations, capacities, and contents.

Deletion can move the last row into the vacated position. The table retains the deleted key's bytes until compaction. Successful compaction preserves every live spelling and value in row order and reports the bytes reclaimed. Rejected compaction returns the original table.

[Contract](../../../library/collections/byte-map/byte_map.truss.md) · [Exact lookup example](https://github.com/finiteloop/truss/blob/main/library/collections/byte-map/tests/exact-lookup/main.truss) · [Compaction example](https://github.com/finiteloop/truss/blob/main/library/collections/byte-map/tests/compaction/main.truss)
