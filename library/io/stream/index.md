<!-- source: library/io/stream/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Stream transfer accounting

Advance a byte cursor across short transfers. Use the same accounting for file, pipe, network, and memory adapters while keeping each adapter’s own retry and end-of-stream policy.

## Contract guarantees

An accepted progress report advances by exactly its positive count within the offered range. An invalid report, interruption, backpressure, EOF, or failure leaves the cursor unchanged. Idle is valid only for an empty offer. These guarantees describe the report and its effect on the cursor. Physical transfer guarantees come from the endpoint.

The memory adapter copies the largest fitting prefix and preserves bytes outside it. Use the pump to retain pending bytes between endpoints, and a wait policy to keep retries within one deadline. [Contract](../../../library/io/stream/stream.truss.md) · [Memory adapter](../../../library/io/stream/memory/memory_contract.truss.md) · [Pump](../../../library/io/stream/pump/index.md) · [Wait policy](../../../library/io/stream/wait/index.md) · [Native endpoints](../../../library/io/stream/native/index.md)
