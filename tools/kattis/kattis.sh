kattis() {
  if [ "${1-}" = q ]; then
    [ "$#" -eq 1 ] || { echo "q takes no arguments" >&2; return 1; }
    command kattis test &&
      command kattis submit --force &&
      kattis next &&
      code -r .
  elif [ "${1-}" = go ] || [ "${1-}" = next ]; then
    local folder
    folder=$(command kattis "$@") && cd -- "$folder"
  else
    command kattis "$@"
  fi
}
