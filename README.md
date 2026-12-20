# Parcel checkpoint

**Where should twelve inspection lanes be used?** With 12 lanes, TabPFN routes 74 drift-exposed placements to inspection versus 63 for the rule, at a cost of three unnecessary checks. With 30 lanes it catches 130 of 135.

**[▶ Watch and try the interactive replay](https://himanshu748.github.io/tabpfn-workshop/inspection/)** · [Download MP4](https://raw.githubusercontent.com/himanshu748/tabpfn-workshop/main/inspection/walkthrough.mp4) · [Actual terminal output](transcript.txt) · [Code](run.py)

## [Does a late warning still help?](study.md)

With 0.8 seconds of delay, the model caught 14 extra at-risk parcels under drift but only one extra under mixed faults.

[Reproduce the comparison](https://github.com/himanshu748/tabpfn-workshop/blob/main/STUDIES.md)

![Results](https://raw.githubusercontent.com/himanshu748/tabpfn-workshop/main/inspection/result.png)

## How it works

Every 1.6 simulated seconds an inspection gate receives one parcel per arm. The earliest warning latches an arm for review. Least recently inspected arms get priority. Use --lag in tenths of a second. Risk means a sensor fault has started, not that an object was damaged. This downstream simulation does not change the recorded arm motion.

## Run locally

From this directory with Python 3.12, run the following commands.


```bash
python run.py
python run.py --lanes 30
```

## Evidence and reproduction

This project uses **existing model runs** from [tabby-senses-lab](https://github.com/himanshu748/tabby-senses-lab). The new contribution is the analysis or decision logic above. No fresh inference is implied. The linked repository contains the model pipeline and data preparation steps. Fresh hosted runs consume allowance. The default demo uses only the Python standard library.

The inputs are compact first-alarm logs for 30 slow-drift and 40 mixed UR5e simulations. Each matrix row is one arm and each column one of six joints. Values are tenths of a second since start, or null for no event. Truth is used only for scoring. Run bash replay.sh upstream to regenerate the detector streams. For each joint take the first sample at or above 0.5 in the replay and threshold probability arrays and the first positive label. Sample index zero corresponds to 0.5 s, with 0.1 s steps. These single alarms differ from the original two-tick encoder policy. This simulation studies downstream decisions with fixed logs and ignores wall-clock inference latency.

[Apache 2.0](LICENSE) covers the project code. Upstream data and models keep their own terms.

## Verify against the source experiment

From this project directory, check out the exact upstream revision and use its outputs directly. For new model calls, follow the [upstream instructions](https://github.com/himanshu748/tabby-senses-lab/tree/3d2a27e936ea62145f625f4bf2382103bcd2fc23).

```bash
SRC=$(mktemp -d)
git clone https://github.com/himanshu748/tabby-senses-lab.git "$SRC"
git -C "$SRC" checkout --detach 3d2a27e936ea62145f625f4bf2382103bcd2fc23
(cd "$SRC" && python -m pip install -r requirements.txt && bash replay.sh)
python rebuild_signals.py "$SRC/replay"
python run.py 
```

## Offline check

Run `python check.py` from the repository root with Python 3.12. This checks the decision logic with bundled inputs without making model calls.

The [interactive demo](https://himanshu748.github.io/tabpfn-workshop/inspection/) is hosted in the shared gallery. This repository contains the standalone project extracted from [the original folder](https://github.com/himanshu748/tabpfn-workshop/tree/main/inspection).
