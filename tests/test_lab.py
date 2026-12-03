import json
import tempfile
import unittest
from pathlib import Path

from lab import generate_records, reset, step, verify, _make_task, _write_jsonl


class EnvironmentTests(unittest.TestCase):
    def test_reset_is_reproducible_and_has_reference_solution(self):
        task, witness = _make_task(17)
        self.assertEqual(task, reset(17))
        self.assertEqual(task, reset(17))
        self.assertEqual(verify(task, witness)["status"], "PASS")
        self.assertEqual(step(task, witness)["status"], "PASS")

    def test_verifier_rejects_duplicate_out_of_range_and_non_integer_indices(self):
        task = {"items": [2, 3], "target": 5}
        self.assertEqual(verify(task, [0, 0])["reason"], "duplicate indices")
        self.assertEqual(verify(task, [2])["reason"], "index out of range")
        self.assertEqual(verify(task, [True])["reason"], "indices must be integers")
        self.assertEqual(verify(task, "0,1")["status"], "FAIL")

    def test_verifier_accepts_exact_sum_and_rejects_wrong_sum(self):
        task = {"items": [2, 3, 8], "target": 5}
        self.assertEqual(verify(task, [0, 1])["status"], "PASS")
        self.assertEqual(verify(task, [0])["status"], "FAIL")

    def test_generation_is_deterministic_and_partitions_all_attempts(self):
        accepted, rejected = generate_records(12)
        self.assertEqual((accepted, rejected), generate_records(12))
        self.assertEqual(len(accepted) + len(rejected), 72)
        self.assertTrue(all(r["verdict"]["status"] == "PASS" for r in accepted))
        self.assertTrue(all(r["verdict"]["status"] == "FAIL" for r in rejected))
        attack = next(r for r in rejected if r["policy"] == "duplicate_index_attack")
        self.assertEqual(attack["verdict"]["reason"], "duplicate indices")
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "accepted.jsonl"
            _write_jsonl(path, accepted)
            self.assertEqual(len(path.read_text(encoding="utf-8").splitlines()), len(accepted))
            self.assertEqual(json.loads(path.read_text(encoding="utf-8").splitlines()[0]), accepted[0])


if __name__ == "__main__":
    unittest.main()
