<!-- source: library/network/poll/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Poll registration identities

Keep a delayed readiness event from reaching a replacement connection after a reactor reuses a slot. Each event carries the slot index and the generation of the registration that created it.

## Contract guarantees

A token matches only its active slot and exact generation. Removing a registration cannot affect another slot or a replacement, and registering in a vacant slot advances its generation. A generation at its maximum cannot wrap. Keep each slot’s generation history for as long as events from that source can still arrive. [Public contract](../../../library/network/poll/poll_slots.truss.md) · [TCP reactor](../../../library/network/tcp/reactor/index.md)
