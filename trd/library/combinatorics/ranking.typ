= Combinadic Rank (Direct Index)

Set-bit positions $p_1 < dots < p_k$, counting from 0. Zero-based index
in increasing-mask order:
$ r = sum_(j=1)^k binom(p_j,j). $
$binom(a,b)=0$ when $b > a >= 0$.

```python
from math import comb

def mask_rank(x):              # x >= 0
    rank, j = 0, 1
    while x:
        bit = x & -x
        rank += comb(bit.bit_length() - 1, j)
        x -= bit
        j += 1
    return rank
```

For $n=4,k=3$: `0111,1011,1101,1110` have ranks `0,1,2,3`.
Empty mask: rank 0. For fixed $n,k$, $0 <= r < binom(n,k)$.
Uses $k$ calls to `comb`, without generating earlier masks.
This is colex order; `itertools.combinations` uses a different order.
Parity: `mask_rank(x) % 2`; residue: `mask_rank(x) % m` for $m>0$.
`comb` is exact; reduce afterward for any modulus.
