<!-- source: library/network/http/two/server/send/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 server send state

Keep the response cursor and flow credit synchronized with completed transport writes. The transport retains each frame's identity and serialized bytes until it accepts the whole frame.

## Contract guarantees

A commit requires the complete frame header and payload. Committing DATA advances the body cursor and debits both windows by exactly its payload length. Committing HEADERS preserves credit. An unknown-length response at EOF can finish with empty DATA, leaving the cursor and both windows unchanged even when stream credit is zero or negative. [Contract](../../../../../../library/network/http/two/server/send/server_send.truss.md) · [Counted response sources](../../../../../../library/network/http/two/server/response/source/index.md)

## Verification

```sh
truss test library/network/http/two/server/send
sh library/network/http/two/server/send/check-linux.sh C0 C2 LOCAL_ARM64_BUILD_IMAGE_ID
```
