<!-- source: library/testing/assertions/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Byte assertions

Compare actual and expected bytes in tests. A failed comparison tells you where the bytes first differ and gives both values, or reports which view ran out first. This works for binary data as well as text.

## Contract guarantees

An equality result establishes identical lengths and contents. A mismatch certifies that all earlier bytes agree and the reported bytes differ. An early end certifies that the shorter view matches the corresponding prefix of the longer one.

[Contract](../../../library/testing/assertions/test_assertions.truss.md) · [Native and replay cases](../../../library/testing/assertions/package.tests.md)

```sh
truss test library/testing/assertions
```
