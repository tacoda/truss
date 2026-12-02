<!-- source: library/network/http/two/header-fragment/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 header fragments

Locate the compressed field bytes carried by HEADERS and CONTINUATION frames. The session enforces frame-size limits and block order. [Field-block assembly](../../../../../library/network/http/two/server/field-block/index.md) · [HTTP/2 header blocks](https://www.rfc-editor.org/rfc/rfc9113.html#section-4.3)

## Contract guarantees

The fragment has exact bounds after excluding HEADERS padding and legacy priority information. A CONTINUATION fragment covers its whole payload. A legacy priority self-dependency returns the bounded fragment alongside the stream error so the session can update HPACK state before resetting the stream. [Contract](../../../../../library/network/http/two/header-fragment/header_fragment.truss.md)
