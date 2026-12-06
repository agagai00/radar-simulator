# Radar Simulator

A Python simulation that measures how noise, sensor update rate, and
target speed affect the position reported by a simplified 2D radar.
The baseline model, reproducible parameter sweeps, and interactive
Matplotlib view are implemented. The recorded default sweep completed
360 seeded runs across 12 conditions.

[Research wiki](https://github.com/agagai00/radar-simulator/wiki) ·
[Verified results](https://github.com/agagai00/radar-simulator/wiki/Results) ·
[Compiled research paper](paper/main.pdf)

## Research questions and scope

1. How does measurement noise affect target position accuracy?
2. How does sensor update rate affect position accuracy?
3. How does target speed affect position accuracy?

The model uses one stationary sensor and one target moving at constant
velocity. At scheduled updates, it adds independent Gaussian noise to the
true Cartesian coordinates. It holds the latest measurement until the next
update and computes Euclidean position error at every sample. The sweeps
vary one factor at a time and summarize error at and between updates.

## Interactive view

![Simulator at 6 seconds, showing the true position and a new noisy measurement](paper/figures/interactive-6s.png)

![Simulator at 8 seconds, showing the moving target and the measurement still held from 6 seconds](paper/figures/interactive-8s.png)

The blue line shows the true path, and the blue dots show the noisy
sensor updates for the scenario. At the selected time, the orange circle
shows the true position and the green diamond shows the held measurement.
The slider selects a one-second sample. **Play/Pause** controls playback,
and the status line displays the last update time and current position
error.

## Install and run

Run these commands from the repository root. The recorded Windows
verification used Python 3.14.4. Use Python 3.14 for the pinned dependencies
and a graphical Matplotlib backend for the interactive window.

### Windows (PowerShell)

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:PYTHONPATH = 'src'
.\.venv\Scripts\python.exe -m radar_simulator.visualization
```

### macOS and Linux

```bash
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
export PYTHONPATH=src
.venv/bin/python -m radar_simulator.visualization
```

Use the same virtual-environment Python and append any of these options to
the visualization command:

| Option | Default | Meaning |
| --- | ---: | --- |
| `--noise-std` | `1.0` | Nonnegative noise standard deviation per coordinate in metres |
| `--update-interval` | `3` | Positive whole seconds between sensor updates |
| `--speed` | `5.0` | Nonnegative target speed in metres per second |
| `--duration` | `20` | Positive whole seconds of simulated time |
| `--seed` | `42` | Nonnegative integer seed |

To reproduce the default sweeps, use `-m radar_simulator.experiments` with
the same environment. This rewrites the two CSVs in `results/` and the
three RMSE plots in `paper/figures/`. The
[Results wiki page](https://github.com/agagai00/radar-simulator/wiki/Results)
records the settings, seed list, and verification.

## Architecture and repository layout

`experiments.py` and `visualization.py` both call `simulation.py`.
The sweep driver runs repeated scenarios and exports error summaries.
The visualizer builds one scenario and reads its samples as the slider moves.

| Path | Contents |
| --- | --- |
| `src/radar_simulator/simulation.py` | Target motion, noisy sample-and-hold measurements, and position error |
| `src/radar_simulator/experiments.py` | One-factor sweeps, per-run and aggregate RMSE, CSVs, and plots |
| `src/radar_simulator/visualization.py` | Interactive Matplotlib view and launch options |
| `tests/` | Baseline, sweep, and headless visualization tests |
| `results/` | Sweep run and summary CSVs |
| `paper/` | LaTeX sources, bibliography, figures, and compiled report |
| `sandbox/` | Space for isolated experiments |
| `requirements.txt` | Pinned Python dependencies |
| `AGENT-LOG.md` | Project verification, authorship, and AI assistance record |

## Completed milestones

| Milestone | Merged change |
| --- | --- |
| Issue #5 | Baseline simulation and verification, PR #6 |
| Issue #7 | Reproducible parameter sweeps, results, and plots, PR #9 |
| Issue #10 | Interactive view and headless tests, PR #11 |
| Source audit | Reviewed visualization references and attribution, PR #12 |
| Research paper | Expanded architecture, results, screenshots, and references, PR #13 |

## Verification

The previously recorded full suite passed **24 tests** using the
noninteractive Agg backend. It covers baseline behavior, reproducible
sweeps, and visualization data and argument handling. Abdullah separately
checked the slider, Play/Pause, noisy and held markers, and the return to
Play at the end in the graphical window. To run the suite, use
`-m pytest` with the virtual-environment Python from the repository root.

## Limitations

The simulation models Cartesian position samples from one target moving
at constant velocity. Its noise and update schedule are simplified. The
implementation omits waveform processing, missed detections, multiple
targets, and tracking filters. The sweeps describe the tested combinations
of settings. They do not estimate interactions among factors or establish
accuracy for physical radar hardware.
