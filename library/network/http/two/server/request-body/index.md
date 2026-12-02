<!-- source: library/network/http/two/server/request-body/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 server request bodies

Enforce Content-Length when a request declares it. Otherwise enforce a server quota. The body budget counts application content and leaves HTTP/2 padding to flow control. [Receive flow](../../../../../../library/network/http/two/receive-flow/index.md)

## Contract guarantees

A successfully declared length equals the decimal Content-Length, and a representable length above quota has its own outcome. Each accepted content extent reduces the remaining budget by exactly its size. A declared body can end only at its stated length, while an undeclared body can end with quota remaining. Excess content and repeated or premature endings produce no replacement state. [Contract](../../../../../../library/network/http/two/server/request-body/server_request_body.truss.md) · [Package cases](../../../../../../library/network/http/two/server/request-body/package.tests.md)
