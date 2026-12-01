<!-- source: library/collections/owning-map/README.md (main) -->

# Owning map

Keep a table of unsigned 64-bit keys and values. The linear and hash providers implement the same association contract. Each update hands back the table owner, so a caller can keep using it even if insertion fails.

## Contract guarantees

Lookup establishes either the unique value for a key or its absence. Inserting, replacing, or removing a key preserves every other association. A failed insertion or removal of a missing key preserves all bindings. The public lemmas let callers carry these facts from one update to the next.

[Contract](../../../library/collections/owning-map/owning_map.truss.md) · [Binding and usage example](../../../library/collections/owning-map/table.md) · [Linear proof](../../../library/collections/owning-map/linear/package.proof/index.md) · [Hash proof](../../../library/collections/owning-map/hash/package.proof/index.md)
