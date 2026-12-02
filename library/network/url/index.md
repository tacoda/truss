<!-- source: library/network/url/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# URL references

Split a URL reference into its scheme, authority, path, query, and fragment without changing its spelling. Parse the raw query before decoding, so a literal ampersand separates fields and an escaped ampersand stays in a field. Repeated keys stay in their original order. Scheme-specific rules, host names, and ports are interpreted by the caller.

## Contract guarantees

A valid reference gives ordered spans within the original bytes. The offsets preserve the distinction between an absent query or fragment and an empty one introduced by its delimiter. A query step advances within the input and identifies literal separators at the reported boundaries. The hexadecimal pair decoder proves the exact output byte and rejects a pair containing a non-hexadecimal digit. Form decoding also interprets a plain plus as a space. [Contract](../../../library/network/url/url.truss.md) · [Package cases](../../../library/network/url/package.tests.md)
