# L1 algorithm references

- [HAKMEM, item 175 (Gosper)](https://www.plover.com/~mjd/misc/hbaker-archive/hakmem/hacks.html#item175):
  next integer with the same number of set bits. The printed Python code uses
  exact integer division and a separate zero-mask case in the generator.
- [Frank Ruskey, Combinatorial Generation, section 4.3, p. 65](https://page.math.tu-berlin.de/~felsner/SemWS17-18/Ruskey-Comb-Gen.pdf#page=86):
  ranking combinations in colex order. With zero-based set-bit positions
  p_1 < ... < p_k, rank = sum(comb(p_j, j)). This order agrees with increasing
  integer masks and differs from lexicographic tuples from itertools.combinations.

`python3 tests/notebook/check_l1.py` extracts the exact printed snippets and
checks LIS/LNDS against quadratic DP, Dijkstra against Floyd-Warshall, and
Gosper generation/direct ranking against independently sorted combinations.
