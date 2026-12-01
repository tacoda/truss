<!-- source: library/database/postgres/client/macos/check.sh (main) -->

```bash
#!/bin/sh
set -eu

here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
exec sh "$here/../../check-lifecycle.sh" darwin "$@"
```
