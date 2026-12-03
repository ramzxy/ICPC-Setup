# Agent instructions

Keep this repo small and general. Follow README.md for the document layout and
file conventions. Prefer ordinary files and existing tools over custom helpers.

## Kattis setup

- Check the user's OS, shell, Python and preferences. Install only missing tools
  in the environment they will use (native or WSL).
- On Linux or WSL with Bash, use `bash tools/kattis/setup-kattis.sh`. Source the generated
  `~/.local/share/cp-prep/kattis-env.sh` to enable the CLI and the shell wrapper.
  Add the source line to Bash startup when setting up a persistent installation.
- The installer can import a downloaded `.kattisrc` and launch `kattis login`.
  Let the user handle those prompts locally. Never expose or commit credentials.
  Submit only when explicitly asked.
- Use `workspaces/` as the user's personal Git repo and `workspaces/kattis/` for
  Kattis problems. The main repo ignores `workspaces/`. On WSL, the clone can
  stay on the Windows drive under `/mnt/c/`.
- `kattis get <id>...` downloads numbered `1.in`/`1.ans` sample pairs and Markdown/HTML statements without
  overwriting existing files. `kattis go <id>` downloads a missing folder and
  enters it; from a problem folder it switches to a sibling.
- `kattis next` offers guided session setup; `kattis login` refreshes it explicitly.
  The user pastes the Cookie header only into the local hidden prompt. Never expose
  or commit that file. Submission tokens cannot read the filtered problem list.
- Run `kattis run [input]`, `kattis test` and `kattis submit` inside the problem
  folder, with no ID. Testing never submits. Submission delegates to the cached,
  unmodified official client from https://github.com/Kattis/kattis-cli.
- `kattis q` tests, submits with `--force`, then enters the next problem and opens
  it with `code -r .`, stopping on failure. Running it explicitly authorizes submission.
- Keep helpers file-based; do not add trackers or setup frameworks.

## Reference edits

Search existing entries before adding one. Keep explanations concise and use
native Typst. Build and inspect changed PDF pages after document edits.
