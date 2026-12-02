<!-- source: library/network/dns/exchange/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Matched DNS replies

Match an A or AAAA reply against the exact question your client sent. This package checks the transaction ID, flags, and echoed question, then identifies the relevant addresses or a CNAME target. The transport must check the source endpoint before calling it. [Reply matching standard](https://www.rfc-editor.org/rfc/rfc5452.html#section-9.1)

## Contract guarantees

An accepted reply gives a bounded answer window or a bounded alias continuation. Address iteration advances within that window and returns typed IPv4 or IPv6 values. Use the returned window with the same immutable packet.

A follow-up question has a different transaction ID and is confined to the reported output prefix. Invalid input or an insufficient destination leaves the destination untouched. The provider detects repeated names within a reply and stops after eight aliases. [Public contract](../../../../library/network/dns/exchange/dns_exchange.truss.md) · [Resolver policy](../../../../library/network/dns/resolver/index.md)
