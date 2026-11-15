# Contest setup: the short version

Use Bash. Work from the contest workspace root whenever you run these commands.

1. Run `mkdir -p contest/tmpl`, then `cd contest`.
2. Type the short Python template from the guide into `tmpl/py.py`.
3. Save the combined terminal-functions block, including the sample-test
   helpers, in `contest/s.sh`. Run `source s.sh` from `contest/` in each
   Bash terminal. Nothing goes in `.bashrc`.
4. Run `tmpl` to create A through N with the Python template. Existing
   solutions are preserved.

```sh
rp A                  # Python, pasted input
rp A 1           # saved input file
rp A < A/1.in         # ordinary redirection also works
tp A                  # all A/*.in against matching A/*.out
rp A 1 > A/1.got       # optional manual capture
diff -bB A/1.out A/1.got
```

Either case is accepted for letters. Directories are uppercase; copied filenames
stay unchanged: `A/py.py`. `tmpl` copies the entire
template directory with `cp -rn tmpl/. "$p"`; `-n` preserves existing files.
The optional input is a basename: `rp A 1` reads `A/1.in`, and `rp A sample`
reads `A/sample.in`. With no input argument, input comes from the terminal or a pipe. Use Ctrl-D
when the program expects EOF.

The functions use the current directory. Stay at the workspace root; run
`source s.sh` in a new Bash terminal. Hooked arrows
in the PDF mark visual wraps: type those fragments as one logical line.
If needed, replace `python3` or `g++` in the functions with the judge's executable.

The Python template contains only `dbg` and `ints()`. Add imports as needed
with `from module import name`:

| Module | Useful imports |
| --- | --- |
| `collections` | `Counter`, `defaultdict`, `deque` |
| `operator` | `itemgetter`, `attrgetter` |
| `heapq` | `heappush`, `heappop`, `heapify` |
| `bisect` | `bisect_left`, `bisect_right` |
| `functools` | `cache`, `cmp_to_key` |
| `itertools` | `accumulate`, `combinations`, `permutations`, `product` |
| `math` | `gcd`, `lcm`, `isqrt`, `comb`, `inf`, `sqrt`, `hypot`, `atan2`, `pi`, `factorial`, `prod` |

Python uses normal string-returning `input()`. The one-line `ints()` helper reads
one line as a list of decimal integers: use `n, m = ints()` or `a = ints()`.
Python aliases `dbg = print`; remove debug calls before testing or submitting,
since they print to stdout along with answers.

For large input/output, you can add these optional aliases:

```python
import sys
input = sys.stdin.readline
write = sys.stdout.write
```

Use either when useful for large, non-interactive input/output. Fast line
input still returns `str`, including the trailing newline; use
`input().rstrip("\r\n")` for text comparisons. It returns `""` at EOF instead
of raising `EOFError`. Integer parsing and `ints()` work with either reader.
For many output lines, collect strings in `out`, then replace the repeated
`print` calls with `write("\n".join(out) + "\n")`. `write` adds no newline of
its own. Normal `print()` remains available.

## Test all provided samples

Save each expected output alongside its input: `A/1.in` with `A/1.out`,
`A/2.in` with `A/2.out`, and so on. `tp A` tests the Python solution.
Lowercase problem letters also work.

The test command uses the shared `_t` helper. Each case
prints its filename and `OK` or `FAIL`, with a diff on mismatches. It continues
through every case, including after a mismatch. This is an output checker:
use `rp` to check execution first, then `tp` to compare sample outputs.
Results are printed per case; there is no overall pass/fail exit status. Remove all
`dbg(...)` calls before comparing output. Expected
`.out` files are read only; use `.got` for manual captures.

Comparison ignores changes in spacing and blank lines, while preserving token
boundaries and line structure. It is a quick check of the provided examples;
problems with custom output validation or numeric tolerances need separate checking.

## Practice shortcut

With this repository available, install the Python template and define the
commands without typing them:

```sh
source /path/to/ICPC-Setup/setup.sh /path/to/contest
cd /path/to/contest
tmpl
```

Sourcing preserves existing templates, current directory and shell options.
It never writes startup files. Executing `bash setup.sh /path/to/contest`
only copies the Python template and prints the source command. The practice installer
is not part of what you type at the contest.

## Optional C++ for one problem

Keep C++ out of `tmpl/`. When needed, save the C++ starter directly as
`A/cpp.cpp` (or the chosen problem letter). Save the extra C++ functions from
the notebook's C++ setup section in `contest/c.sh`, then run `source c.sh`.
Load `s.sh` first: `tc` reuses its `_t` helper. The other problem directories
stay Python-only.

With this repository available, from the contest workspace:

```sh
source /path/to/ICPC-Setup/optional/cpp/c.sh
cp -n /path/to/ICPC-Setup/optional/cpp/cpp.cpp A/cpp.cpp
rc A                    # compile and run, terminal input
rc A 1                  # read A/1.in
tc A                    # compile once and test every sample
```

Repeat the source command in each terminal where you need C++. Compilation
failure stops `rc`/`tc` before an old executable can run. Every sample runs
even if earlier cases fail. C++ `dbg(x)` prints to stdout using `cout`;
remove debug calls before testing or submitting.

C++ `main()` starts with only the fast-I/O setup. It disables synchronization
with C stdio and automatic flushing of `cout` before `cin` reads. Use C++
streams consistently and flush explicitly for interactive problems.

## Without terminal functions

```sh
python3 A/py.py < A/1.in
g++ -std=c++17 -O2 A/cpp.cpp -o A/A
./A/A < A/1.in
```

The guide has the full Python and C++ syntax/API reference, including optional
faster input and numeric formatting when needed.
