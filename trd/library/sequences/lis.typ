= LIS / LNDS

Longest strictly increasing subsequence length ($<$).
Time $O(n log n)$, space $O(n)$; $n =$ `len(a)`. Empty input returns 0.
`tails[k]`: smallest endpoint for a subsequence of length $k+1$ seen so far.
Replace the first tail $>= x$, or append.

```python
from bisect import bisect_left

def lis_length(a):
    tails = []
    for x in a:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
```

*LNDS* ($<=$): change the import and call to `bisect_right` (first tail $>x$).
`[2,2,2]`: LIS = 1, LNDS = 3.
Returns length only; `tails` need not itself be a subsequence.
Replace entries; `insort` would make it $O(n^2)$.
