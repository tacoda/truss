<!-- source: library/network/ip-address/ip_address.truss · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```rust
enum IpVersion { InvalidIp, Ipv4Literal, Ipv6Literal }

// IPv4 uses the low 32 bits. IPv6 uses both words, high word first.
// Scope is the numeric IPv6 interface index, if present.
record IpLiteral { kind: IpVersion, high: UInt64, low: UInt64, scope: UInt32 }

contract IpAddress {
    // Parse a whole bare numeric literal. IPv4 accepts four decimal octets.
    // IPv6 accepts hex groups, one ::, a final dotted tail, and a decimal %scope.
    function parse(input: &Slice<UInt8>) -> IpLiteral effects { read(input) }
}
```
