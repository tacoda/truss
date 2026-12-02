<!-- source: library/io/files/local/linux/README.md · built from main @ 1d9b68d0dde09d4273c5fd9a56bbc9fbe4205a67 -->

# ARM64 Linux Files provider

Use the Files contract in a statically linked ARM64 Linux package. File and directory owners carry kernel descriptors. Stable positioned reads rely on the caller maintaining the same live regular descriptor and its fixed contents and length. [Files contract](../../../../../library/io/files/files.truss.md)

Temporary creation tries up to 100 exclusive names in place of the template’s final six `X` bytes. An occupied name is left alone. Failed or exhausted creation restores the template. Use same-directory publication to replace an artifact atomically. [File publication](../../../../../library/io/file-publication/index.md)

Directory iteration delivers counted names. An entry whose filesystem leaves its type unclassified reports neither directory nor regular file. Compiler source discovery requires those entry types. The linked evidence relies on the kernel’s counted transfers, metadata, and descriptor ownership. [Provider](../../../../../library/io/files/local/linux/linux_files.truss.md)
