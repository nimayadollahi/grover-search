"""Regression tests for the phase oracle defined in the educational notebook."""
import ast
import json
from pathlib import Path
import unittest

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator


def load_phase_oracle():
    """Load only the oracle definition; do not execute notebook experiments."""
    notebook = Path(__file__).resolve().parents[1] / "Grover Search.ipynb"
    data = json.loads(notebook.read_text(encoding="utf-8"))
    for cell in data["cells"]:
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"])
        if not source.lstrip().startswith("def phase_oracle("):
            continue
        tree = ast.parse(source)
        definition = next(
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "phase_oracle"
        )
        namespace = {"QuantumCircuit": QuantumCircuit}
        exec(compile(ast.Module(body=[definition], type_ignores=[]),
                     str(notebook), "exec"), namespace)
        return namespace["phase_oracle"]
    raise RuntimeError("phase_oracle definition not found")


class PhaseOracleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.phase_oracle = staticmethod(load_phase_oracle())

    def test_invalid_inputs(self):
        cases = [
            ([], "cannot be empty"),
            ([""], "at least one bit"),
            (["001", "01"], "length"),
            (["0a1"], "non-binary"),
            ([1], "bitstring"),
            (["0", "1"], "All states are marked"),
        ]
        for marked, message in cases:
            with self.subTest(marked=marked):
                with self.assertRaisesRegex(ValueError, message):
                    self.phase_oracle(marked)

    def test_single_qubit_phase_signs(self):
        for marked in (["0"], ["1"]):
            with self.subTest(marked=marked):
                expected = np.diag([
                    -1 if str(i) in marked else 1 for i in range(2)
                ])
                np.testing.assert_allclose(
                    Operator(self.phase_oracle(marked)).data, expected, atol=1e-12
                )

    def test_multiple_targets_and_duplicates(self):
        marked = ["001", "111", "001"]
        expected = np.diag([
            -1 if format(i, "03b") in marked else 1 for i in range(8)
        ])
        np.testing.assert_allclose(
            Operator(self.phase_oracle(marked)).data, expected, atol=1e-12
        )


if __name__ == "__main__":
    unittest.main()
