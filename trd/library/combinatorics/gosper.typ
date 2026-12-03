= Gosper's Hack / Combination Masks

All $binom(n,k)$ masks with $k$ set bits, in increasing order.
Bit $i$ selects element $i$ (rightmost bit is 0).
`next_mask`: $x > 0$. `masks`: $0 <= k <= n$; $k=0$ yields only 0.
Constant word operations per step; Python integer costs grow with bit width.

```python
def next_mask(x):
    c = x & -x                 # lowbit
    r = x + c
    return r | (((r ^ x) >> 2) // c)

def masks(n, k):
    x = (1 << k) - 1
    while x < (1 << n):
        yield x
        if x == 0:
            break
        x = next_mask(x)
```

$n=4,k=3$: `0111, 1011, 1101, 1110`.
The next mask can exceed $n$ bits; the generator stops at $2^n$.
