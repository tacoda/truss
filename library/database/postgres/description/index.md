<!-- source: library/database/postgres/description/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# PostgreSQL row and parameter descriptions

Read PostgreSQL’s descriptions before decoding a row or preparing parameter values. The package exposes type identifiers and text or binary formats while leaving column names as spans in the original payload.

## Contract guarantees

Each returned column name ends at its first NUL and fits the caller’s budget. The type identifier and format come from the corresponding wire bytes, and the next cursor is inside the supplied payload. A successful parameter description accounts for exactly the advertised number of type identifiers, and an indexed lookup gives the identifier’s exact wire value.

The inline provider also checks complete row payload consumption and decodes signed metadata. [Contract](../../../../library/database/postgres/description/postgres_description.truss.md) · [Tests](../../../../library/database/postgres/description/package.tests.md)
