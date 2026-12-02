<!-- source: library/network/http/two/frame-turn/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# HTTP/2 frame turns

Connect HTTP/2 frame boundaries to a transport that can pause partway through a read or write. The transport retains partial frames and queued bytes across turns. An identical retry requires the pending bytes and offer to stay stable.

## Contract guarantees

The next read extent stays within receive capacity. A write offer stays within the queued frame and the transport's quantum. Only a positive count within the offer advances the cursor, and it advances by exactly that count. [Contract](../../../../../library/network/http/two/frame-turn/frame_turn.truss.md) · [Linux check](../../../../../library/network/http/two/frame-turn/check-linux.sh.md) · [Reactor fixture](https://github.com/finiteloop/truss/blob/main/library/network/http/two/tests/reactor/README.md)
