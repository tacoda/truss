<!-- source: library/network/tls-stream/client/pump/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# TLS client transport policy

Decide what a TLS client should do with the current engine state and deadline. Pending handshake output takes priority over reading or handing the application an authenticated connection.

## Contract guarantees

A turn expires at its absolute deadline. Before that deadline, the decision distinguishes an authenticated close from transport EOF. A transfer acknowledgement advances the ciphertext cursor by exactly the positive count accepted within the offered window. Keep the remainder pending after a short acknowledgement.

The caller supplies the observed time, engine state, and transfer count. Their accuracy is a premise of the policy. [Contract](../../../../../library/network/tls-stream/client/pump/pump.truss.md) · [Native cases](https://github.com/finiteloop/truss/blob/main/library/network/tls-stream/client/pump/tests/policy/main.truss)
