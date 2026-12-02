<!-- source: library/network/http/server/body-sink/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP request body sink windows

Respect sink backpressure without losing HTTP framing progress. The application keeps the decoded content and corresponding wire bytes available until the sink has accepted the entire staged payload. The application owns sink publication and terminal error policy.

## Contract guarantees

Positive progress advances by exactly the acknowledged count. Partial progress retains the outstanding payload and releases no wire bytes. The final acknowledgment releases the entire staged wire span. Invalid or no-progress acknowledgments leave the window unchanged and release no input. [Contract](../../../../../library/network/http/server/body-sink/body_sink.truss.md) · [Reactor example](https://github.com/finiteloop/truss/blob/main/library/network/http/server/request-plan/tests/reactor/README.md)
