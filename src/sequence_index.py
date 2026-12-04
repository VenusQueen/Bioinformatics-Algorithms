"""Educational exact sequence indexing; not a production aligner."""
from collections import Counter

def suffix_array(text):
    return sorted(range(len(text)), key=lambda i: text[i:])

def lcp_array(text, sa=None):
    """Kasai algorithm; LCP[0]=0, LCP[i] compares adjacent suffixes."""
    sa = suffix_array(text) if sa is None else sa
    n = len(text)
    rank = [0] * n
    for i, pos in enumerate(sa):
        rank[pos] = i
    lcp = [0] * n
    h = 0
    for pos in range(n):
        r = rank[pos]
        if r == 0:
            h = 0
            continue
        other = sa[r-1]
        while pos+h < n and other+h < n and text[pos+h] == text[other+h]:
            h += 1
        lcp[r] = h
        h = max(0, h-1)
    return lcp

def terminated(text):
    if "$" in text or any(c <= "$" for c in text):
        raise ValueError("Input must exclude the sentinel and use characters ordered after '$'")
    return text + "$"

def bwt(text):
    t = terminated(text)
    return "".join(t[(i-1) % len(t)] for i in suffix_array(t))

def inverse_bwt(last):
    if last.count("$") != 1 or any(c < "$" for c in last):
        raise ValueError("BWT requires one lexicographically smallest sentinel")
    counts = Counter(last)
    starts = {}
    offset = 0
    for c in sorted(counts):
        starts[c] = offset
        offset += counts[c]
    seen = Counter()
    lf = []
    for c in last:
        lf.append(starts[c] + seen[c])
        seen[c] += 1
    row = last.index("$")
    out = []
    for _ in range(len(last)-1):
        row = lf[row]
        out.append(last[row])
    result = "".join(reversed(out))
    if bwt(result) != last:
        raise ValueError("Invalid single-text BWT")
    return result

class FMIndex:
    """Full suffix array and dense occurrence tables for teaching."""
    def __init__(self, text):
        self.text = terminated(text)
        self.sa = suffix_array(self.text)
        self.last = "".join(self.text[(i-1) % len(self.text)] for i in self.sa)
        counts = Counter(self.last)
        self.starts = {}
        self.occ = {}
        offset = 0
        for c in sorted(counts):
            self.starts[c] = offset
            offset += counts[c]
            prefix = [0]
            for x in self.last:
                prefix.append(prefix[-1] + (x == c))
            self.occ[c] = prefix

    def interval(self, pattern):
        if not pattern or "$" in pattern:
            raise ValueError("Pattern must be nonempty and exclude sentinel")
        lo, hi = 0, len(self.last)
        for c in reversed(pattern):
            if c not in self.starts:
                return 0, 0
            lo = self.starts[c] + self.occ[c][lo]
            hi = self.starts[c] + self.occ[c][hi]
            if lo >= hi:
                return lo, lo
        return lo, hi

    def count(self, pattern):
        lo, hi = self.interval(pattern)
        return hi-lo

    def locate(self, pattern):
        lo, hi = self.interval(pattern)
        return sorted(self.sa[lo:hi])
