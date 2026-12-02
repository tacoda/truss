<!-- source: library/text/unicode/casefold/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Unicode default case folding

Prepare Unicode text for caseless comparison. Fold each scalar with the Unicode 16.0.0 default mapping and compare the resulting scalar sequences. A fold can expand one character into several, as in `ß` becoming `ss`. [Unicode default case folding](https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-3/)

## Contract guarantees

A valid input returns one to three valid scalars in order. An invalid code point returns zero results, and unused result fields are zero. The specific mappings come from the Unicode 16.0.0 data.

[Contract](../../../../library/text/unicode/casefold/casefold.truss.md) · [Unicode data license](../../../../library/text/unicode/inline/UNICODE-LICENSE.txt/index.md)

```sh
truss test library/text/unicode/casefold
```
