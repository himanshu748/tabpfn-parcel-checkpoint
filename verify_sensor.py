"""Replay every policy from saved alarms and audit first-hit timing."""
import json
from pathlib import Path
from run import sort

report = json.loads(Path("sensor_result.json").read_text())
assert report["seed"] != report["train_seed"]
assert set(report["scenarios"]) == {"creep", "mixed"}
for scenario, record in report["scenarios"].items():
    signals = record["signals"]
    for matrix in signals.values():
        assert len(matrix) == report["arms"] and all(len(row) == 6 for row in matrix)
        assert all(t is None or (5 <= t <= 128 and (t - 5) % 4 == 0)
                   for row in matrix for t in row)
    for model in ("TabPFN", "rule"):
        for k in [2, 4, 8]:
            actual = sort(signals, model, k, 0)
            assert list(actual) == record["results"][model][str(k)]
        counts = dict(on_or_after=0, premature=0, missed=0, healthy_alarm=0)
        for truth, alarms in zip(signals["truth"], signals[model]):
            for start, alarm in zip(truth, alarms):
                if start is None:
                    counts["healthy_alarm"] += int(alarm is not None)
                elif alarm is None:
                    counts["missed"] += 1
                elif alarm < start:
                    counts["premature"] += 1
                else:
                    counts["on_or_after"] += 1
        print(scenario, model, counts)
    # Always fill available lanes, rotating arms without looking at any scores.
    signals["rotation"] = [[0] for _ in signals["truth"]]
    for k in (2, 4, 8):
        print(scenario, k, "lanes, exposed / unnecessary / missed",
              {name:sort(signals, name, k, 0) for name in ["rotation", "TabPFN", "rule"]})
