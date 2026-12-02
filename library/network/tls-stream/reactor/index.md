<!-- source: library/network/tls-stream/reactor/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# TLS readiness reactor

Serve two TLS 1.3 peers from one listener. Each slot has its own handshake, readiness, and transfer state, so the application can work on one peer while another is blocked. Accept fixes a peer's deadline and returns a slot generation. Check that generation before acting on a readiness event.

Listen with `TlsHttpAuto` to enable `h2` and `http/1.1` on the same port. After authentication, `negotiated_protocol` reports the current slot generation’s selected protocol. `Some(TlsNoAlpn)` reports an authenticated peer without an ALPN selection. HTTPS callers can use HTTP/1.1 for that peer.

## Contract guarantees

The scheduling proof intersects observed readiness with requested interests and gives cancellation priority. A stale event cannot advance a replacement peer through the provider. A reported transfer count is positive and within the offer. Receive preserves bytes outside the reported prefix and leaves the destination untouched when it makes no progress.

The provider requires the exact offered prefix when retrying a suspended write. Readiness and TLS authentication rely on the selected native providers. General cross-task cancellation and progress for higher-level HTTP drivers remain open. [Contract](../../../../library/network/tls-stream/reactor/tls_reactor.truss.md) · [Scheduling contract](../../../../library/network/tls-stream/reactor/schedule/schedule.truss.md) · [Live cases](https://github.com/finiteloop/truss/blob/main/library/network/tls-stream/tests/openssl/README.md)
