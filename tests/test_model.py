import math
import shutil
import tempfile
import unittest
from pathlib import Path

import pysd

ROOT = Path(__file__).resolve().parents[1]
MODEL_SOURCE = ROOT / "models" / "model.mdl"
GENERATED_MODEL = ROOT / "src" / "crc_screening" / "gen" / "model.py"


def load_model():
    return pysd.load(GENERATED_MODEL)


class ModelTests(unittest.TestCase):
    def test_initial_values_euler_step_and_equilibrium(self):
        results = load_model().run(return_columns=["A", "B", "C"])
        self.assertEqual(list(results.loc[0]), [0, 0, 1])
        self.assertEqual(list(results.loc[0.125]), [0.125, 0, 1])
        self.assertEqual(results.index[-1], 20)
        equilibrium = (math.sqrt(5) - 1) / 2
        for value in results.loc[20]:
            self.assertAlmostEqual(value, equilibrium, places=4)

    def test_link_polarities(self):
        def rates(a, b, c):
            return (
                load_model()
                .run(
                    initial_condition=(0, {"A": a, "B": b, "C": c}),
                    return_timestamps=[0],
                    return_columns=["A change", "B change", "C change"],
                )
                .iloc[0]
            )

        baseline = rates(0.4, 0.2, 0.8)
        self.assertGreater(rates(0.4, 0.2, 0.9)["A change"], baseline["A change"])
        self.assertGreater(rates(0.5, 0.2, 0.8)["B change"], baseline["B change"])
        self.assertLess(rates(0.4, 0.3, 0.8)["C change"], baseline["C change"])

    def test_generated_model_matches_vensim_source(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "model.mdl"
            shutil.copyfile(MODEL_SOURCE, source)
            translated = pysd.read_vensim(source)
            expected = translated.run(return_columns=["A", "B", "C"])
        actual = load_model().run(return_columns=["A", "B", "C"])
        self.assertTrue(actual.equals(expected))


if __name__ == "__main__":
    unittest.main()
