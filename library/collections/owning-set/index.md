<!-- source: library/collections/owning-set/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Owning set

Store unique unsigned 64-bit keys and test membership. Start with an empty set and carry the returned owner through updates. Use separate sets for distinct key domains. The supplied record and byte key capabilities give a lossless identity for two `UInt32` fields or exactly eight bytes.

## Contract guarantees

Membership returns the first matching index or proves the key absent from the live view. Inserting an absent key preserves the prior entries and gives its exact new index. Inserting a key already present returns the existing index and the same storage, even at the capacity limit. Failed growth returns the original allocation and contents.

Removal keeps the allocation. It may move the last entry into the vacated slot, so iteration order can change. Removing a missing key preserves the entire set.

[Set contract](../../../library/collections/owning-set/owning_set.truss.md) · [Record keys](../../../library/collections/record-keys/record_keys.truss.md) · [Byte keys](../../../library/collections/byte-keys/byte_keys.truss.md) · [Offline relink and failure tests](https://github.com/finiteloop/truss/blob/main/library/collections/owning-set/tests/check.py)
