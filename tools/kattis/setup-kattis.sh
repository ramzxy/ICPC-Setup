#!/usr/bin/env bash
set -euo pipefail

tool_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
data="$HOME/.local/share/cp-prep"
venv="$data/kattis-venv"
bin="$data/bin"
activate="$data/kattis-env.sh"

if ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
  echo 'Install Python 3.10 or newer, then rerun this script.' >&2
  exit 1
fi
if ! python3 -m venv "$venv"; then
  echo 'Could not create the virtual environment. Check that Python venv support is installed.' >&2
  exit 1
fi
"$venv/bin/python" -m pip install lxml requests 'markdownify>=1.2'

mkdir -p "$bin"
printf '#!/usr/bin/env bash\nexec %q %q "$@"\n' \
  "$venv/bin/python" "$tool_dir/kattis.py" > "$bin/kattis"
chmod +x "$bin/kattis"
printf 'export PATH=%q:"$PATH"\nsource %q\n' "$bin" "$tool_dir/kattis.sh" > "$activate"

valid_config() {
  "$venv/bin/python" - "$1" <<'PY'
from configparser import ConfigParser, Error
import sys

config = ConfigParser(interpolation=None)
try:
    config.read(sys.argv[1], encoding="utf-8-sig")
    valid = (
        config.get("user", "username", fallback="").strip()
        and any(config.get("user", field, fallback="").strip()
                for field in ("token", "password"))
        and config.get("kattis", "hostname", fallback="").strip()
    )
except (Error, UnicodeError):
    valid = False
sys.exit(0 if valid else 1)
PY
}

credentials="$HOME/.kattisrc"
if valid_config "$credentials"; then
  echo 'Using your existing ~/.kattisrc for submissions.'
else
  printf '\n%s\n' \
    'For submissions, sign in and download your personal .kattisrc:' \
    'https://open.kattis.com/download/kattisrc'
  if [[ -e "$credentials" || -L "$credentials" ]]; then
    echo 'Your existing ~/.kattisrc could not be read as a Kattis config. Replace it manually with the download.'
  elif [[ -t 0 ]] && read -r -p 'Path to the downloaded file (Enter to skip): ' download && [[ -n "$download" ]]; then
    if [[ "$download" == '~/'* ]]; then
      download="$HOME/${download:2}"
    fi
    if [[ -f "$download" ]] && valid_config "$download" && install -m 600 -- "$download" "$credentials"; then
      echo 'Saved ~/.kattisrc for submissions.'
    else
      echo 'Could not import that file. Check the path and rerun setup.'
    fi
  else
    echo 'Save it as ~/.kattisrc when ready, and run chmod 600 ~/.kattisrc.'
  fi
fi

if [[ ! -s "$HOME/.kattis-cookies.txt" ]]; then
  printf '\n%s\n' 'The optional website session lets kattis next find your easiest unsolved problem.'
  if [[ -t 0 ]] && read -r -p 'Set up the website session now? [y/N] ' answer && [[ "$answer" == [yY] || "$answer" == [yY][eE][sS] ]]; then
    "$bin/kattis" login || echo 'Run kattis login when ready to try again.'
  else
    echo 'Run kattis login later, or follow the prompt from kattis next.'
  fi
fi

printf '\n%s\n\n  %s\n\n%s\n' \
  'To enable kattis in this terminal, run:' \
  'source "$HOME/.local/share/cp-prep/kattis-env.sh"' \
  'Add that line to ~/.bashrc to enable it in new Bash terminals.'
