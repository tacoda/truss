<!-- source: library/database/postgres/client/linux/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# PostgreSQL on ARM64 Linux

This provider connects the shared SQL lifecycle to PostgreSQL over direct TLS 1.3. It uses the same target format, authentication, query limits, and transaction behavior as the Darwin binding. The approved native bundle supplies the TLS engine and the runtime libraries it loads. [Connection and query profile](../../../../../library/database/postgres/client/macos/index.md) · [Engine and loader profile](../../../../../library/network/tls-stream/engine/backend/index.md)

To run the loopback PostgreSQL 18.1 check, point `TRUSS_RUSTLS_NATIVE_DIR` at the prepared engine, GCC runtime, libc, and loader. The runner verifies both compiler images against the pinned native closure. [Fixture runner](../../../../../library/database/postgres/client/linux/check.sh.md)

Maintain the shared protocol body in the Darwin source. After syncing a change to Linux, refresh the provider lock and proof and relock its consumers. [Shared provider source](../../../../../library/database/postgres/client/macos/darwin_postgres.truss.md)

```sh
sh library/database/postgres/client/linux/sync-sources.sh --write
sh library/database/postgres/client/linux/sync-sources.sh --check
```
