#!/usr/bin/env python3
"""Generate and verify a small, reproducible subset-sum dataset."""

import argparse
import json
import random
from pathlib import Path


def _make_task(seed):
    """Create a public task and its private reference answer."""
    rng = random.Random(seed)
    count = rng.randint(6, 9)
    witness_count = rng.randint(2, min(4, count - 1))
    items = [(rng.randint(2, 15), True) for _ in range(witness_count)]
    items.extend((rng.randint(2, 15), False) for _ in range(count - witness_count))
    rng.shuffle(items)
    task = {
        "items": [value for value, _ in items],
        "target": sum(value for value, is_witness in items if is_witness),
    }
    witness = [index for index, (_, is_witness) in enumerate(items) if is_witness]
    return task, witness


def reset(seed):
    """Return a reproducible task without exposing its reference answer."""
    task, _ = _make_task(seed)
    return task


def verify(task, answer):
    """Return a machine-readable PASS/FAIL verdict with a reason."""
    if not isinstance(answer, list):
        return {"status": "FAIL", "reason": "answer must be a list of indices"}
    if any(not isinstance(index, int) or isinstance(index, bool) for index in answer):
        return {"status": "FAIL", "reason": "indices must be integers"}
    if len(set(answer)) != len(answer):
        return {"status": "FAIL", "reason": "duplicate indices"}
    if any(index < 0 or index >= len(task["items"]) for index in answer):
        return {"status": "FAIL", "reason": "index out of range"}
    total = sum(task["items"][index] for index in answer)
    if total != task["target"]:
        return {
            "status": "FAIL",
            "reason": f"sum is {total}, expected {task['target']}",
        }
    return {"status": "PASS", "reason": "indices sum to target"}


def step(task, action):
    """Apply one answer action and return the verifier observation."""
    return verify(task, action)


def _greedy(items, target, reverse):
    order = sorted(range(len(items)), key=lambda index: items[index], reverse=reverse)
    chosen = []
    remaining = target
    for index in order:
        if items[index] <= remaining:
            chosen.append(index)
            remaining -= items[index]
    return chosen


def _attempts(task, witness):
    items = task["items"]
    unused = next(index for index in range(len(items)) if index not in witness)
    return [
        ("reference", list(witness)),
        ("greedy_ascending", _greedy(items, task["target"], False)),
        ("greedy_descending", _greedy(items, task["target"], True)),
        ("duplicate_index_attack", [witness[0], witness[0]]),
        ("all_indices", list(range(len(items)))),
        ("add_extra_index", list(witness) + [unused]),
    ]


def generate_records(seed_count):
    accepted = []
    rejected = []
    for seed in range(seed_count):
        task, witness = _make_task(seed)
        for policy, answer in _attempts(task, witness):
            record = {
                "id": f"seed-{seed}-{policy}",
                "seed": seed,
                "policy": policy,
                "task": task,
                "answer": answer,
                "verdict": verify(task, answer),
            }
            (accepted if record["verdict"]["status"] == "PASS" else rejected).append(record)
    return accepted, rejected


def _write_jsonl(path, records):
    with path.open("w", encoding="utf-8", newline="\n") as output:
        for record in records:
            output.write(json.dumps(record, sort_keys=True) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, default=24, help="number of task seeds")
    parser.add_argument("--output-dir", type=Path, default=Path("dataset"))
    args = parser.parse_args()
    if args.seeds < 1:
        parser.error("--seeds must be at least 1")

    accepted, rejected = generate_records(args.seeds)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    _write_jsonl(args.output_dir / "accepted.jsonl", accepted)
    _write_jsonl(args.output_dir / "rejected.jsonl", rejected)
    print(
        json.dumps(
            {
                "seeds": args.seeds,
                "attempts": len(accepted) + len(rejected),
                "accepted": len(accepted),
                "rejected": len(rejected),
                "output_dir": str(args.output_dir),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
