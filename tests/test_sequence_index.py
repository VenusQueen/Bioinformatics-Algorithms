import itertools
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from sequence_index import suffix_array, lcp_array, bwt, inverse_bwt, FMIndex

class IndexTests(unittest.TestCase):
    def test_suffix(self):
        self.assertEqual(suffix_array("banana"), [5,3,1,0,4,2])
    def test_lcp(self):
        self.assertEqual(lcp_array("banana"), [0,1,3,0,0,2])
    def test_bwt(self):
        self.assertEqual(bwt("banana"), "annb$aa")
    def test_roundtrip(self):
        for t in ("", "A", "AAAA", "GATTACA", "banana"):
            self.assertEqual(inverse_bwt(bwt(t)), t)
    def test_locate(self):
        self.assertEqual(FMIndex("GATAGATA").locate("GATA"), [0,4])
    def test_absent(self):
        self.assertEqual(FMIndex("ACGT").count("TT"),0)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            FMIndex("AC$GT")
        with self.assertRaises(ValueError):
            FMIndex("ACGT").count("")
    def test_exhaustive_binary_sequences(self):
        for n in range(6):
            for chars in itertools.product("AC", repeat=n):
                t = "".join(chars)
                idx = FMIndex(t)
                self.assertEqual(inverse_bwt(idx.last), t)
                for k in range(1,4):
                    for pchars in itertools.product("AC", repeat=k):
                        p = "".join(pchars)
                        expected = [i for i in range(len(t)) if t.startswith(p,i)]
                        self.assertEqual(idx.locate(p), expected)
                        self.assertEqual(idx.count(p), len(expected))

if __name__ == "__main__":
    unittest.main()
