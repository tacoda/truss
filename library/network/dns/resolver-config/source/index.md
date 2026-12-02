<!-- source: library/network/dns/resolver-config/source/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Resolver configuration source

Read a bounded resolver configuration snapshot from a regular file. Use the explicit-path operation for an application-chosen file, or the system operation for the platform’s trusted `/etc/resolv.conf`. The explicit path refuses a final symlink. The system path follows administrator-managed links.

## Contract guarantees

A successful load reports a count that fits in scratch. The provider distinguishes an exact fit from overflow and closes the file before reporting success. The first-server operation checks the complete snapshot before returning a bounded span and a typed numeric address.

A coherent snapshot requires stable file contents during the read. The proof relies on returning file operations and finite runs of interruptions. The compatibility file supplies default unicast settings. Per-interface and per-domain resolution require platform resolver APIs. [Public contract](../../../../../library/network/dns/resolver-config/source/resolver_config_source.truss.md) · [Explicit-path fixture](../../../../../library/network/dns/resolver-config/source/check.sh.md) · [System discovery fixture](https://github.com/finiteloop/truss/blob/main/library/network/dns/configured/client/tests/loopback/system/README.md)
