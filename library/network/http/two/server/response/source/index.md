<!-- source: library/network/http/two/server/response/source/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 counted response sources

Stream a response from a producer such as a file. A producer may return a short read, pause, or reach EOF. The server retains a produced prefix across transport retries before reading again. [Send state](../../../../../../../library/network/http/two/server/send/index.md)

## Contract guarantees

A read grant starts at the committed response cursor and requires an empty wire queue. A positive read report selects exactly the counted prefix within the grant. For a declared extent the prefix is final exactly when it reaches the end. For an unknown extent an EOF report has zero bytes. The send contract can then terminate the stream with empty DATA even without credit.

The caller ties each read to the live stream and its actual queue. The contract checks producer reports and assumes the producer supplied the reported bytes. [Contract](../../../../../../../library/network/http/two/server/response/source/response_source.truss.md) · [Live fixture](https://github.com/finiteloop/truss/blob/main/library/network/http/two/tests/reactor/README.md)
