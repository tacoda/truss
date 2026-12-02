<!-- source: library/network/dns/resolver-config/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Resolver configuration snapshots

Read the numeric nameservers, search suffixes, and supported options in a counted `resolv.conf` snapshot. The parser distinguishes malformed recognized settings from directives and options outside its profile. It leaves server selection and search precedence to the caller. [Configured DNS policy](../../../../library/network/dns/configured/index.md)

## Contract guarantees

Accepted lines and tokens advance within the original snapshot. Returned arguments identify bounded spans, and supported numeric options fall within their preset ranges. The caller supplies a line-length limit and can validate a whole snapshot before applying any settings. [Public contract](../../../../library/network/dns/resolver-config/resolver_config.truss.md) · [Linux resolver file conventions](https://man7.org/linux/man-pages/man5/resolv.conf.5.html)
