# Competitive programming

- `trd/`: Typst document, reference library, build script, PDF and contest `s.sh`.
- `tools/kattis/`: Kattis command, Bash wrapper and installer.
- `workspaces/`: your personal practice repo, ignored by the main repo.

## Reference document

Requires Python 3 and Typst. Edit `trd/team.typ` for cover details:

```sh
python3 trd/build.py
```

This builds `trd/team-reference.pdf`: cover, four-column chapter lookup and alphabetical entry index, then
three-column references grouped by library folder, with page information in the footer. The generated PDF and include file are ignored by Git.

Add or edit `.typ` files in `trd/library/`. Start each entry with `= Title` and use
normal Typst text, math and code blocks. Entries stay together when they fit a column; longer entries can split. Files are included automatically in
folder/name order. Folder names become topic headings. Chapters have a separate quick lookup;
the flat index lists individual entries alphabetically by title. Use `--generate-only` to refresh includes without compiling.

## Personal workspaces

Use `workspaces/` as your personal practice repo. From the main repo, run
`git init workspaces` to start one, or `git clone YOUR_REPO_URL workspaces`
if you already have one and the destination is empty. The main repo ignores
this directory, so commit and push practice files from within `workspaces/`.
Keep Kattis credentials in your home directory.

## Kattis

From the clone root, run these commands in Bash on Linux or WSL with Python
3.10+ and `venv` support:

```bash
bash tools/kattis/setup-kattis.sh
source "$HOME/.local/share/cp-prep/kattis-env.sh"
```

Setup installs the dependencies in a virtual environment and offers to import
your personal [Kattis configuration file](https://open.kattis.com/download/kattisrc)
for submissions. In WSL, a file in Windows Downloads has a path like
`/mnt/c/Users/Alice/Downloads/.kattisrc`. Paste that path without shell quotes.
The optional website session is set up through `kattis login`.
Add the `source` line to `~/.bashrc` to enable the command in new terminals.

Create and enter your Kattis folder with `mkdir -p workspaces/kattis` and `cd workspaces/kattis`. Then run:

```sh
kattis get cold hello   # Download folders without changing directory
kattis go cold         # Download if missing, then enter cold/
kattis run             # Interactive stdin
kattis run 1           # Read 1.in; full filenames also work
kattis test            # All .in/.ans pairs; nonzero exit if any fail
kattis submit          # Current problem, with official confirmation
kattis q               # Test, submit automatically, next problem, code -r .
kattis go hello        # Switch to a sibling problem
```

Each folder contains `<id>.py`, flat samples, `statement.md` and `statement.html`.
Samples are numbered in natural filename order: `1.in`/`1.ans`, `2.in`/`2.ans`,
and so on. Downloads preserve existing files. Markdown keeps formulas and sample code blocks. Saved statements load images,
styling and math assets online.
Tests compare whitespace-separated tokens and continue after failures. Numeric tokens
allow absolute or relative error up to `1e-6`; two integer tokens compare exactly.
This is a local check; the problem statement defines the judge's actual tolerance.
Submission delegates to the unmodified [official client](https://github.com/Kattis/kattis-cli),
cached in `.build/`. Its options are forwarded (`kattis submit --help`).
`kattis q` skips confirmation using the official client's `--force` option.
It stops on any failed step; submission waits for the verdict before advancing.

`kattis next` enters an unsolved problem, downloading it if needed. The default
is the easiest unsolved problem. Use `kattis config` to change how `next` and
the final step of `q` pick a problem:

```bash
kattis config                              # Show current settings
kattis config --next random                # Pick randomly across matching problems
kattis config --difficulty 2.5 4            # Keep the current mode and set an inclusive range
kattis config --next easiest --difficulty 3 5
kattis config --any-difficulty              # Clear the range and keep the mode
kattis config --reset                       # Restore easiest with no range
```

Settings are saved per user in `~/.kattis-settings.json`. Both modes check your
account each time and can include previously tried problems. If the website
session is missing or expired, `next` offers guided setup. You can also
run `kattis login` explicitly. The guide explains how to copy your signed-in
browser's Cookie header and paste it into a hidden terminal prompt. The command
verifies it before saving `~/.kattis-cookies.txt` with private permissions.
Submission continues to use `~/.kattisrc`; no browser extension is needed.
