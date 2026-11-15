# Optional C++ fallback

The default workspace uses Python. Load these commands only when a problem
needs C++; keep `cpp.cpp` out of the default `tmpl/` directory.

After sourcing the normal setup, run from your contest workspace:

```sh
source /path/to/ICPC-Setup/optional/cpp/c.sh
cp -n /path/to/ICPC-Setup/optional/cpp/cpp.cpp A/cpp.cpp
rc A 1
tc A
```

`c.sh` defines `rc` (compile and run) and `tc` (compile once, test all samples).
`tc` reuses `_t` from the default setup; source `setup.sh` or your handwritten
`s.sh` first. Copy the starter only into the chosen problem directory.

For manual contest setup, the C++ section of the notebook prints both files.
Save the functions in `contest/c.sh` and the starter as `A/cpp.cpp`.
