<!-- source: library/database/postgres/client/linux/check.sh · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

```bash
#!/bin/sh
set -eu

here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
platform=linux
if [ "${1:-}" = --amd64 ]; then
    platform=linux-amd64
    shift
fi
exec sh "$here/../../check-lifecycle.sh" "$platform" "$@"
```
