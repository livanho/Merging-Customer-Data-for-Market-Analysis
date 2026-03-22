import os
import sys
import unittest

# Ensure the `src` directory is importable when running tests from the repository root
ROOT = os.path.dirname(os.path.dirname(__file__))
SRC_DIR = os.path.join(ROOT, "src")
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from merge import merge
class TestMergeFunction(unittest.TestCase):

    # ---- Normal Cases ----
    def test_normal_case(self):
        arr1 = [101,104,107,0,0,0]
        arr2 = [102,105,108]
        merge(arr1, 3, arr2, 3)
        self.assertEqual(arr1, [101,102,104,105,107,108])

    def test_interleaving(self):
        arr1 = [1,3,5,0,0,0]
        arr2 = [2,4,6]
        merge(arr1, 3, arr2, 3)
        self.assertEqual(arr1, [1,2,3,4,5,6])

    def test_all_second_array_bigger(self):
        arr1 = [1,2,3,0,0,0]
        arr2 = [4,5,6]
        merge(arr1, 3, arr2, 3)
        self.assertEqual(arr1, [1,2,3,4,5,6])

    # ---- Edge Cases ----
    def test_no_elements_in_second(self):
        arr1 = [103]
        arr2 = []
        merge(arr1, 1, arr2, 0)
        self.assertEqual(arr1, [103])

    def test_no_elements_in_first(self):
        arr1 = [0,0,0]
        arr2 = [1,2,3]
        merge(arr1, 0, arr2, 3)
        self.assertEqual(arr1, [1,2,3])

    def test_duplicate_values(self):
        arr1 = [2,2,3,0,0,0]
        arr2 = [2,3,3]
        merge(arr1, 3, arr2, 3)
        self.assertEqual(arr1, [2,2,2,3,3,3])