<!-- source: library/network/dns/resolver/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# DNS resolver session policy

Coordinate retries, TCP fallback, and aliases for a DNS query to a specific numeric resolver. The caller supplies the exact question, transport observations, and monotonic time. The configured client supplies those inputs for a live lookup. [Configured DNS client](../../../../library/network/dns/configured/client/index.md)

## Contract guarantees

A reply that yields addresses, an alias, or a TCP retry must match the configured peer and be observed before the same absolute deadline. A follow-up consumes the shared alias budget only when a new question is staged. Carry the budget and deadline across the exchange, including TCP fallback.

Successful publication gives a bounded address count and preserves the destination after those addresses. Rejected publication leaves the whole destination untouched. Use the accepted window with the same unchanged packet. [Public contract](../../../../library/network/dns/resolver/dns_resolver.truss.md) · [Alias chain fixture](https://github.com/finiteloop/truss/blob/main/library/network/dns/resolver/tests/chain/main.truss)
