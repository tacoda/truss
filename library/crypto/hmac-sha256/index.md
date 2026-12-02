<!-- source: library/crypto/hmac-sha256/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HMAC-SHA-256

Use a shared secret key to produce a 32-byte authentication tag for a message. A recipient with the same key can recompute the tag to check the message. [HMAC specification](https://datatracker.ietf.org/doc/html/rfc2104#section-2)

## Contract guarantees

With a disjoint destination of at least 32 bytes and admitted key and message lengths, authentication completes and preserves any bytes after the tag. The message length limit accounts for the HMAC pad. A rejected call leaves the entire destination untouched.

The provider proves the normalized key and both HMAC pads byte for byte. Independent vectors check the complete tag. Making the full tag equation available to callers remains open. [Public contract](../../../library/crypto/hmac-sha256/hmac_sha256.truss.md) · [Provider proof](../../../library/crypto/hmac-sha256/inline/package.proof/index.md) · [Native and replay cases](../../../library/crypto/hmac-sha256/package.tests.md)
