<!-- source: library/network/tcp/turn/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Nonblocking TCP

Drive TCP connections one step at a time from an event loop. Connect, accept, and transfer calls attempt progress without waiting. The caller controls deadlines and can wait for a listener, two streams, and an optional wake together.

## Contract guarantees

A receive publishes only its counted prefix. Without progress it preserves the entire destination. Sends can accept a shorter prefix than offered, so retry from the acknowledged offset. EOF and host failure have distinct results. Closing consumes the owner. Retirement vacates a peer slot before attempting to close its descriptor, and write shutdown leaves the receive half usable.

Group waits report events for the requested interests. A confirmed wake takes precedence over socket events and remains latched. If you reuse a group slot, match queued application events to the current connection before dispatch. The package relies on the host’s nonblocking socket and poll semantics. [Public contract](../../../../library/network/tcp/turn/tcp_turn.truss.md) · [Native cases](../../../../library/network/tcp/turn/package.tests.md)
