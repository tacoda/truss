<!-- source: library/crypto/pbkdf2-sha256/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# PBKDF2-SHA-256

Derive the first 32 bytes of PBKDF2 output from password and salt bytes using HMAC-SHA-256. The calling protocol chooses password preparation and the permitted salt and iteration budgets. [PBKDF2 specification](https://datatracker.ietf.org/doc/html/rfc8018#section-5.2)

## Contract guarantees

An admitted request completes in exactly the requested number of HMAC calls and preserves the destination after the 32-byte result. A request outside the caller’s budgets or the package’s limits, including its 128-byte salt cap, performs zero rounds and leaves the destination untouched.

The provider proves the exact salt input to the first HMAC and that each later round consumes the preceding tag. Independent vectors check the resulting block. The proof of the cumulative XOR over all tags remains open. [Public contract](../../../library/crypto/pbkdf2-sha256/pbkdf2_sha256.truss.md) · [Provider proof](../../../library/crypto/pbkdf2-sha256/inline/package.proof/index.md) · [Native and replay cases](../../../library/crypto/pbkdf2-sha256/package.tests.md)
