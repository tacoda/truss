<!-- source: library/network/http/two/flow-control/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 outbound flow control

A peer grants send credit to the connection and to individual streams. DATA consumes both, so one stream can be blocked while another can still send. The session commits both windows when it queues DATA and applies an initial window change to every active stream. [Peer settings](../../../../../library/network/http/two/settings/index.md) · [HTTP/2 flow control](https://www.rfc-editor.org/rfc/rfc9113.html#section-5.2)

## Contract guarantees

A DATA reservation debits both windows by exactly the payload length, including padding. An empty END_STREAM can use zero credit even when stream credit is negative. A WINDOW_UPDATE increment matches the wire's nonzero 31-bit value. Changing the initial window adjusts stream credit by the signed difference and can leave a stream with negative credit. The connection window is independent. [Contract](../../../../../library/network/http/two/flow-control/flow_control.truss.md)
