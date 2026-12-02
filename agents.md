# Agents: consuming this site as markdown

Every HTML page on this site has a markdown twin: replace the `.html`
extension with `.md` (directory pages use `index.md`). Markdown twins of
source files contain the raw file contents in a fenced code block.

- [llms.txt](llms.txt) — machine-readable index of this site (llms.txt format)

Every page footer shows the `main` commit the site was built from, and each
markdown twin carries it in a `<!-- built from main @ … -->` comment.
- [Language manual](index.md)
- [Example programs](examples/index.md)
- [Standard library](library/index.md)
- [Compiler docs](compiler/index.md)
