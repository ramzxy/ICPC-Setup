"""Extract printed code; compare representative implementations with brute force."""
from pathlib import Path
from itertools import product, combinations
from random import Random
from math import inf
import re

ROOT = Path(__file__).resolve().parents[2]
names = ['arrays','ranges','graphs','trees-dp','strings','numbers','geometry','algebra']
ns, count = {}, 0
for name in names:
    text = (ROOT / f'notebook/sections/encyclopedia/{name}.tex').read_text()
    for label, code in re.findall(r'\\begin\{lstlisting\}\[label=(enc:[^\]]+)\]\n(.*?)\\end\{lstlisting\}', text, re.S):
        exec(compile(code, label, 'exec'), ns)
        count += 1

rng = Random(28)
for n in range(1, 15):
    for _ in range(12):
        a = [rng.randrange(-8,9) for _ in range(n)]
        bit = ns['Fenwick'](n)
        seg = ns['SegTree'](a)
        lazy = ns['LazyMax'](n)
        for i,x in enumerate(a): bit.add(i,x); lazy.add(i,i+1,x)
        for l in range(n):
            for r in range(l+1,n+1):
                assert bit.query(l,r) == sum(a[l:r])
                assert seg.query(l,r) == min(a[l:r])
                assert lazy.query(l,r) == max(a[l:r])
        for _ in range(8):
            l = rng.randrange(n); r = rng.randrange(l+1,n+1); v = rng.randrange(-5,6)
            lazy.add(l,r,v)
            for i in range(l,r): a[i] += v
            assert lazy.query(0,n) == max(a)
        assert ns['max_subarray'](a) == max(sum(a[l:r]) for l in range(n) for r in range(l+1,n+1))
        h = [abs(x) for x in a]
        assert ns['histogram_area'](h) == max(min(h[l:r])*(r-l) for l in range(n) for r in range(l+1,n+1))
        for k in range(1,n+1):
            assert ns['window_min'](a,k) == [min(a[i:i+k]) for i in range(n-k+1)]
        assert ns['bounded_subarrays'](h,10) == sum(sum(h[l:r]) <= 10 for l in range(n) for r in range(l+1,n+1))

for n in range(8):
    for chars in product('ab', repeat=n):
        s = ''.join(chars)
        sa = ns['suffix_array'](s)
        assert sa == sorted(range(n), key=lambda i: s[i:])
        odd, even = ns['manacher'](s)
        assert sum(odd)+sum(even) == sum(s[l:r] == s[l:r][::-1] for l in range(n) for r in range(l+1,n+1))
        go, link, length = ns['suffix_automaton'](s)
        assert sum(length[v]-length[link[v]] for v in range(1,len(go))) == len({s[l:r] for l in range(n) for r in range(l+1,n+1)})
        i = ns['minimal_rotation'](s)
        assert s[i:]+s[:i] == min((s[j:]+s[:j] for j in range(n)), default='')
        patterns = ['a','b','aa','ab','ba','aba']
        want = [sum(s.startswith(p,i) for i in range(n+1)) for p in patterns]
        assert ns['aho_counts'](s,patterns) == want
        for p in patterns:
            assert ns['kmp'](s,p) == [i for i in range(n+1) if s.startswith(p,i)]

for n in range(5000):
    assert ns['is_prime'](n) == (n >= 2 and all(n%d for d in range(2,int(n**.5)+1)))
for _ in range(500):
    n,m,a,b = rng.randrange(20),rng.randrange(1,20),rng.randrange(-20,20),rng.randrange(-20,20)
    assert ns['floor_sum'](n,m,a,b) == sum((a*i+b)//m for i in range(n))
    x = [rng.randrange(-4,5) for _ in range(rng.randrange(1,15))]
    y = [rng.randrange(-4,5) for _ in range(rng.randrange(1,15))]
    want = [0]*(len(x)+len(y)-1)
    for i,u in enumerate(x):
        for j,v in enumerate(y): want[i+j] += u*v
    assert ns['convolution'](x,y) == [v % 998244353 for v in want]

for n in range(2,7):
    for _ in range(30):
        edges = [(u,v,rng.randrange(6)) for u in range(n) for v in range(n) if u != v and rng.random() < .3]
        f = ns['Dinic'](n)
        for u,v,c in edges: f.add(u,v,c)
        cuts = [sum(c for u,v,c in edges if mask>>u&1 and not mask>>v&1)
                for mask in range(1<<n) if mask&1 and not mask>>(n-1)&1]
        assert f.flow(0,n-1) == min(cuts)

print(f'Encyclopedia: {count} printed snippets loaded; range, array, string, prime, floor-sum, NTT and max-flow checks passed')
