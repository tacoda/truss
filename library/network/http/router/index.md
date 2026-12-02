<!-- source: library/network/http/router/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP routing

Route requests by method and encoded path. The router considers entries in table order and compares path spelling verbatim, including percent escapes. The query plays no part in selection. The provider distinguishes a known path with an unsupported method from a missing path.

## Contract guarantees

A match identifies an in-range entry and a catalog span whose bytes exactly equal the requested path. The selected method agrees with the request, with a specific HEAD rule that selects GET and marks the response body for suppression. [Contract](../../../../library/network/http/router/http_router.truss.md)
