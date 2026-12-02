<!-- source: library/text/unicode/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Unicode properties

Look up the general category, scalar validity, or whitespace status of a code point using Unicode 16.0.0. This package works on code points. Use the UTF-8 decoder to read them from text. [Unicode character database](https://www.unicode.org/reports/tr44/tr44-33.html)

## Contract guarantees

Scalar validity excludes surrogates and values above U+10FFFF. The whitespace predicate matches the Unicode `White_Space` ranges. A general category is available for every code point through U+10FFFF, including the surrogate range. The contract establishes when a category is present. Category values come from the pinned database.

[Contract](../../../library/text/unicode/unicode.truss.md) · [Case conversion](../../../library/text/unicode/case/index.md) · [Case folding](../../../library/text/unicode/casefold/index.md) · [Normalization](../../../library/text/unicode/normalization/index.md) · [Unicode data license](../../../library/text/unicode/inline/UNICODE-LICENSE.txt/index.md)

```sh
truss test library/text/unicode
```
