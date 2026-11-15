#!/usr/bin/env bash
# Practice: source /path/to/ICPC-Setup/setup.sh [workspace]
# At the contest, type the Python template and the marked command block.

# BEGIN CONTEST COMMANDS
tmpl() {
    local p
    for p in {A..N}; do
        cp -rn tmpl/. "$p"
    done
}
rp() {
    local p=${1^^} input=/dev/stdin
    [ "$#" -gt 1 ] && input="$p/$2.in"
    python3 "$p/py.py" < "$input"
}
_t() (
    for f in "$1"/*.in; do
        echo "$f"
        "${@:2}" < "$f" | diff -bB "${f%.in}.out" - &&
            echo OK || echo FAIL
    done
)
tp() { _t "${1^^}" rp "$1"; }
# END CONTEST COMMANDS

# Installer for practice machines. No exits, shell-option changes, or rc edits.
_icpc_install() {
    local setup_source setup_target
    if [ "$#" -gt 1 ] || { [ "$#" -eq 1 ] && [ -z "$1" ]; }; then
        printf 'Usage: source setup.sh [workspace]\n' >&2; return 2
    fi
    if [ -n "${BASH_VERSION:-}" ]; then
        setup_source=${BASH_SOURCE[0]}
    else printf 'Use Bash.\n' >&2; return 2
    fi
    setup_source=$(cd -- "$(dirname -- "$setup_source")" && pwd) || return
    setup_target=${1:-.}
    mkdir -p -- "$setup_target/tmpl" || return
    setup_target=$(cd -- "$setup_target" && pwd) || return
    if [ -e "$setup_target/tmpl/py.py" ] || [ -L "$setup_target/tmpl/py.py" ]; then
        printf 'Kept existing tmpl/py.py\n'
    else
        cp "$setup_source/tmpl/py.py" "$setup_target/tmpl/py.py" || return
        printf 'Created tmpl/py.py\n'
    fi
    printf '\nWorkspace: %s\n' "$setup_target"
    printf 'Enable commands in each terminal with:\nsource %q %q\n' "$setup_source/setup.sh" "$setup_target"
    printf 'cd into that workspace, then: tmpl    rp A 1    tp A\n'
}
if _icpc_install "$@"; then
    unset -f _icpc_install
else
    unset -f _icpc_install
    false
fi
