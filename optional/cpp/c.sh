_c() { g++ -std=c++17 -O2 "$1/cpp.cpp" -o "$1/$1"; }
rc() {
    local p=${1^^} input=/dev/stdin
    [ "$#" -gt 1 ] && input="$p/$2.in"
    _c "$p" && "./$p/$p" < "$input"
}
tc() {
    local p=${1^^}
    _c "$p" && _t "$p" "./$p/$p"
}
