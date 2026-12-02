<!-- source: library/network/http/two/server/response/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 server response turns

Plan one final response after the request ends. Compressed fields fit in a single HEADERS frame. If the response has a body, the transport splits it into DATA frames as credit permits.

## Contract guarantees

HEADERS precedes DATA. An empty or suppressed body ends in HEADERS without consuming flow credit. Each DATA proposal selects the largest remaining prefix allowed by the frame cap and both flow windows, debits the exact payload length, and marks END_STREAM exactly at the end. The transport applies the proposal after accepting the entire frame. [Contract](../../../../../../library/network/http/two/server/response/server_response.truss.md) · [Send state](../../../../../../library/network/http/two/server/send/index.md) · [Live fixture](https://github.com/finiteloop/truss/blob/main/library/network/http/two/tests/reactor/README.md)
