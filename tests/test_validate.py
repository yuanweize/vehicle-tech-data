import unittest
from tools.validate import calculate_kw, kw_to_ps, validate

class DataValidation(unittest.TestCase):
    def test_dataset(self):
        result = validate()
        self.assertEqual(result["module_rows"], 4)
        self.assertEqual(result["observation_rows"], 6)
        self.assertGreater(result["release_fingerprints"], 0)

    def test_power_math(self):
        self.assertAlmostEqual(calculate_kw(100, 9549.3), 100.0)
        self.assertAlmostEqual(kw_to_ps(190), 258.328, places=2)

if __name__ == "__main__":
    unittest.main()
