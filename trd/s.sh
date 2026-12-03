r() {
  python3 "$1/$1.py" < "$1/$2.in"
}

t() {
  for f in "$1"/*.in; do
    [ -f "$f" ] || continue
    echo "$f"
    python3 "$1/$1.py" < "$f" | diff -w - "${f%.in}.ans"
  done
}
