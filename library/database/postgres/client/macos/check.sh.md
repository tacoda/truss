<!-- source: library/database/postgres/client/macos/check.sh · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```bash
#!/bin/sh
set -eu

here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
exec sh "$here/../../check-lifecycle.sh" darwin "$@"
```
