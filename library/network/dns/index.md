<!-- source: library/network/dns/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# System DNS lookup

Resolve a hostname through the macOS system resolver. Choose IPv4 or IPv6 and receive the first usable stream address from the resolver’s first result. For explicit nameservers, search suffixes, or attempt deadlines, use the configured DNS client. [Configured DNS client](../../../library/network/dns/configured/client/index.md)

## Contract guarantees

Lookup returns a typed IPv4 or IPv6 address, including a scope for IPv6, or a typed error. The Darwin provider rejects names outside its bounded ASCII hostname profile before calling the host. The operating system controls name interpretation, search domains, address ordering, lookup duration, and DNS trust.

The adapter copies address bytes into the result and releases the host’s result list before returning. Its linked audit assumes the Darwin SDK layout and a live, readable resolver result. [Public contract](../../../library/network/dns/dns.truss.md) · [Darwin provider proof](../../../library/network/dns/system/macos/package.proof/index.md) · [Darwin harness](https://github.com/finiteloop/truss/blob/main/library/network/dns/tests/check.py)
