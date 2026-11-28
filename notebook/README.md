# Current NWERC guide

Edit `notebook.tex`; print `notebook.pdf`. Numbering starts at reference page 1
after the cover. Page 1 contains separate Python, L1-algorithm and general-reference indexes
and workspace setup. Each reference part starts on a fresh page; content flows
across columns within that part. The setup page has directory structure and Bash
and Python on the left, Bash in the middle, and imports on the right.
Each setup source file stays in one column.

The limit for this edition is 25 PDF pages including the cover. The index follows
labels automatically, and the build rejects more than 24 reference pages. Pale blue,
purple and peach page headers match the Python, L1-algorithm
and general-reference index headings.

## Sources

| Path | Purpose |
| --- | --- |
| `notebook.tex` | Shared layout, colors and page-separated reading order |
| `sections/index.tex`, `sections/encyclopedia-index-*.tex` | Indexes with automatic page references; encyclopedia entries are alphabetical |
| `sections/workspace*.tex` | Directory/Python, Bash and import-table setup blocks |
| `../tmpl/`, `../setup.sh` | Default Python starter and terminal functions |
| `sections/python-language.tex` | Python syntax and standard-library APIs |
| `sections/l1-algorithms.tex` | Recently used algorithms: LIS/LNDS, Dijkstra, combination masks and ranking |
| `sections/l1-SOURCES.md` | Combination-generation/ranking sources and verification notes |
| `sections/encyclopedia.tex`, `sections/encyclopedia/` | Flat list of 120 algorithm/math entries; Python snippets, conditions and notation |
| `sections/encyclopedia/SOURCES.md` | Sources and snippet verification notes |
| `update-index.py` | Regenerates the three alphabetical encyclopedia index columns |
| `sections/math/`, `sections/algorithm-notes.tex` | Earlier formula/roadmap sources, retained for history; not active inputs |

Reusable implementations are in [../reference/](../reference/README.md), with
checks in [../tests/](../tests/README.md). Older chapters and print snapshots
are in [../archive/](../archive/README.md); they are not active notebook inputs.

## Build

From the repository root:

```sh
bash notebook/build.sh
```

Requires Python 3, TeX Live or MiKTeX with `latexmk` and the packages listed in the main
source. Build files and visual checks go in the ignored `.build/` directory.
The exported `notebook.pdf` is the print copy; refresh it after source edits.
An optional output directory passed to `build.sh` is relative to `notebook/`.

After adding/renaming encyclopedia headings, run `python3 notebook/update-index.py`
before compiling in an editor. `build.sh` does this automatically.
The printed setup reads the Python template and marked function block in
`../setup.sh`. If that block moves, update its listing line range in
`sections/workspace-bash.tex`.
Keep examples compatible with Python 3.10,
then check compilation, page boundaries and the rendered PDF after changes.
