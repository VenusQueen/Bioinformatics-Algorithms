import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from sequence_index import suffix_array, lcp_array, bwt, FMIndex

text = "GATTACAGATTACA"
pattern = "TACA"
index = FMIndex(text)
print("Sequence:", text)
print("Suffix array:", suffix_array(text))
print("LCP:", lcp_array(text))
print("BWT:", bwt(text))
print("Pattern:", pattern)
print("Matches (zero-based):", index.locate(pattern))
