<!-- source: library/network/ip-address/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Numeric IP addresses

Parse a bare IPv4 or IPv6 literal for use with a numeric socket endpoint. IPv6 accepts compressed forms, a final dotted IPv4 tail, and a decimal interface scope. Supply the address alone, with no brackets or port. [IPv6 text forms](https://www.rfc-editor.org/rfc/rfc4291#section-2.2)

## Contract guarantees

Parsing only reads the supplied bytes. The result distinguishes IPv4, IPv6, and invalid input. IPv4 uses one numeric word. IPv6 uses two, high word first, plus the optional scope. Independent reference cases check the literal-to-address conversion. [Public contract](../../../library/network/ip-address/ip_address.truss.md) · [Reference comparison](https://github.com/finiteloop/truss/blob/main/library/network/ip-address/tests/check.py)
