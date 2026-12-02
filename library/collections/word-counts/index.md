<!-- source: library/collections/word-counts/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Word counts

Count occurrences of arbitrary byte strings and retain the original spelling of each distinct key. The application decides where each word starts and ends. Either the linear or hash provider supports the same checked lookup and update.

## Contract guarantees

With valid row spans and an empty or complete index, exact lookup returns the matching spelling and count, or proves the key absent. Bounded observation also requires unique keys and counts within the caller's bound. It increments exactly one matching row or appends an absent key with count one. Every unrelated key and count is preserved. A failed observation preserves the initialized rows and bytes.

Collecting a table hands back its row and byte storage with the same contents and allocation identities.

[Contract](../../../library/collections/word-counts/word_counts.truss.md) · [Caller proof for bounded observation](https://github.com/finiteloop/truss/blob/main/library/collections/word-counts/tests/exact-bounded/observation.truss) · [Selected-key example](https://github.com/finiteloop/truss/blob/main/library/collections/word-counts/tests/selected-key/selected-key.truss)
