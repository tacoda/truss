<!-- source: library/database/postgres/sasl/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# PostgreSQL SASL framing

Read a server’s SASL mechanism offer and exchange responses using PostgreSQL framing. The caller selects a mechanism and applies its channel-binding policy.

## Contract guarantees

Authentication results identify the wire authentication code and the exact payload span within the caller’s budget. Mechanism traversal returns bounded names in wire order and identifies the list terminator. A successful response write copies the supplied mechanism data unchanged, fits the frame budget, and preserves the destination suffix. Rejection leaves the whole destination intact.

Native vectors check the complete frontend frames. [Contract](../../../../library/database/postgres/sasl/postgres_sasl.truss.md) · [Tests](../../../../library/database/postgres/sasl/package.tests.md)
