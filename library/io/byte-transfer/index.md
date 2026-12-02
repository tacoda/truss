<!-- source: library/io/byte-transfer/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# Byte transfer

Keep a write cursor in step with a destination that may accept only part of each offer. After an interrupted write, retry from the same cursor.

## Contract guarantees

The cursor advances by exactly the acknowledged count when the report indicates positive progress within the offered window. A stopped attempt or invalid report leaves it unchanged, even at the maximum cursor value. The destination’s own contract determines which bytes it accepted. [Contract](../../../library/io/byte-transfer/byte_transfer.truss.md)
