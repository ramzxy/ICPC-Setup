# Encyclopedia sources and checks

Code is written for the notebook in Python, with contracts, complexities and
cross-entry dependencies printed alongside it. Primary algorithm references:

- [CP Algorithms](https://cp-algorithms.com/): graph, range-query, string and
  number-theoretic algorithm descriptions.
- [Dinic](https://cp-algorithms.com/graph/dinic.html): residual networks,
  level graphs and current-edge blocking flows.
- [Convolution/NTT](https://cp-algorithms.com/algebra/fft.html): transform
  construction and finite-field constraints.
- [Suffix automata](https://cp-algorithms.com/string/suffix-automaton.html):
  suffix links, cloning and distinct-substring counting.
- [Python standard library](https://docs.python.org/3/library/): standard APIs.
- [Existing mathematics sources](../math/SOURCES.md): provenance of the
  retained formula entries, now printed at the same level as algorithms.

Run `python3 tests/notebook/check_encyclopedia.py`: extracts and loads the exact
69 labelled code blocks, then checks representative range structures, arrays,
string algorithms, primality, floor sums, convolution and flow against independent
brute-force results. This is not a claim of exhaustive correctness for every
algorithm. Existing mathematics and L1 checks remain separate.

Run `python3 notebook/update-index.py` after editing entry headings.
