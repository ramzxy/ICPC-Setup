"""Check the exact printed LIS/LNDS snippets against a quadratic DP oracle."""
from itertools import product
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[2]
TEX = (ROOT / "notebook/sections/team-algorithms.tex").read_text()


def listing(label):
    pattern = r"\\begin\{lstlisting\}\[[^\]]*label=" + re.escape(label)
    pattern += r"\]\s*\n(.*?)\\end\{lstlisting\}"
    match = re.search(pattern, TEX, re.S)
    assert match, f"Missing printed snippet: {label}"
    return match[1]


def oracle(a, nondecreasing):
    dp = []
    for i, x in enumerate(a):
        dp.append(1 + max((dp[j] for j in range(i)
                          if a[j] < x or (nondecreasing and a[j] == x)),
                         default=0))
    return max(dp, default=0)


def main():
    cases = [a for n in range(8) for a in product((-1, 0, 1), repeat=n)]
    cases += [tuple(range(100)), tuple(range(100, 0, -1)),
              (10**18, -10**18, 0, 0, 10**18)]
    expected = [(oracle(a, False), oracle(a, True)) for a in cases]
    source = listing("team:lis:python")
    for nondecreasing in (False, True):
        namespace = {}
        code = source.replace("bisect_left", "bisect_right") if nondecreasing else source
        exec(compile(code, "printed LIS", "exec"), namespace)
        for a, answers in zip(cases, expected):
            original = list(a)
            assert namespace["lis_length"](original) == answers[nondecreasing], a
            assert original == list(a), "The function must not modify its input"
    print(f"Python LIS/LNDS: {len(cases)} cases matched quadratic DP")


if __name__ == "__main__":
    main()
