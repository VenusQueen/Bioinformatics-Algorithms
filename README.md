# Bioinformatics Algorithms: Sequence Indexing

**Tasnim Ansari | M.S. Bioinformatics & Computational Biology | University of Maryland**

## Overview

This educational software project explores exact sequence searching using fundamental algorithms studied in BIOI607 (Data Structures and Algorithms for Bioinformatics). The implementations and tests were developed during portfolio preparation to demonstrate the course concepts; they are not presented as original submitted assignment files.

## Methods

| Algorithm | Purpose | Complexity in this implementation |
|---|---|---|
| Suffix array | Sort suffix starting positions | Naive suffix materialization uses quadratic character storage |
| Longest common prefix (Kasai) | Measure shared prefixes between adjacent suffixes | Linear time after suffix array construction |
| Burrows-Wheeler transform | Rearrange characters using suffix order and a unique sentinel | Dominated by suffix array construction |
| Inverse BWT | Reconstruct a terminated sequence using LF mapping | LF reconstruction is linear after alphabet sorting; validation rebuilds the BWT |
| FM-index | Count and locate exact matches by backward search | Dense occurrence tables use O(nσ) time and space; backward search uses O(m) time; locating k matches also sorts the positions |

Here n is sequence length, m is query length, σ is alphabet size and k is match count. The FM-index stores the entire suffix array; this is an instructional implementation, not a compressed production index.

## Run locally

Requires Python 3, standard library only.

```bash
python examples/demo.py
python -m unittest discover -s tests -v
```

The synthetic demonstration searches GATTACAGATTACA for TACA, with expected zero-based positions 3 and 10.

## Repository structure

- [Sequence indexing algorithms](src/sequence_index.py)
- [Synthetic demonstration](examples/demo.py)
- [Regression tests](tests/test_sequence_index.py)

The tests compare FM-index searches against direct substring matching over small exhaustive synthetic sequences and check BWT round trips. No biological benchmark or original assignment outputs are claimed.

## Limitations

Exact string matching only; no mismatches, gapped alignment, reverse-strand search or ambiguity-code interpretation. Naive suffix sorting and dense rank tables are intended for small examples, not whole genomes. Input must exclude the reserved sentinel character.

[Academic website](https://venusqueen.github.io/) · [Genome assembly algorithms](https://github.com/VenusQueen/Genome-Assembly-Algorithms)
