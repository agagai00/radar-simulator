"""Tests for the parameter-sweep experiments."""

import csv
import math

import pytest

from radar_simulator.experiments import (
    _summarize_errors,
    run_parameter_sweeps,
)


def _get_values(rows, field):
    values = set()
    for row in rows:
        values.add(row[field])
    return values


def test_sweeps_repeat_and_write_files(tmp_path):
    settings = {
        "noise_stds_m": (0.0, 1.0),
        "update_intervals_steps": (1, 2),
        "target_speeds_mps": (3.0, 4.0),
        "seeds": (12, 31),
        "duration_seconds": 4.0,
        "time_step_seconds": 1.0,
    }

    first = run_parameter_sweeps(
        **settings,
        results_dir=tmp_path / "first" / "results",
        figures_dir=tmp_path / "first" / "figures",
    )
    second = run_parameter_sweeps(
        **settings,
        results_dir=tmp_path / "second" / "results",
        figures_dir=tmp_path / "second" / "figures",
    )

    assert first == second
    assert len(first["runs"]) == 12
    assert len(first["summaries"]) == 6

    raw_path = tmp_path / "first" / "results" / "parameter_sweep_runs.csv"
    summary_path = tmp_path / "first" / "results" / "parameter_sweep_summary.csv"
    assert raw_path.is_file()
    assert summary_path.is_file()

    raw_rows = []
    with raw_path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            raw_rows.append(row)

    summary_rows = []
    with summary_path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            summary_rows.append(row)

    assert len(raw_rows) == 12
    assert len(summary_rows) == 6
    assert "rmse_all_m" in raw_rows[0]
    assert "rmse_at_updates_m" in raw_rows[0]
    assert "rmse_between_updates_m" in raw_rows[0]

    figure_names = [
        "noise_sweep.png",
        "update_interval_sweep.png",
        "target_speed_sweep.png",
    ]
    for name in figure_names:
        figure_path = tmp_path / "first" / "figures" / name
        assert figure_path.is_file()


def test_each_sweep_changes_one_factor(tmp_path):
    result = run_parameter_sweeps(
        noise_stds_m=(0.0, 2.0),
        update_intervals_steps=(2, 4),
        target_speeds_mps=(5.0, 15.0),
        seeds=(0,),
        duration_seconds=4,
        results_dir=tmp_path / "results",
        figures_dir=tmp_path / "figures",
    )

    by_sweep = {}
    for row in result["runs"]:
        sweep_name = row["sweep"]
        if sweep_name not in by_sweep:
            by_sweep[sweep_name] = []
        by_sweep[sweep_name].append(row)

    noise_rows = by_sweep["measurement_noise"]
    assert _get_values(noise_rows, "update_every_steps") == {5}
    assert _get_values(noise_rows, "target_speed_mps") == {10.0}
    assert _get_values(noise_rows, "noise_std_m") == {0.0, 2.0}

    interval_rows = by_sweep["update_interval"]
    assert _get_values(interval_rows, "noise_std_m") == {1.0}
    assert _get_values(interval_rows, "target_speed_mps") == {10.0}
    assert _get_values(interval_rows, "update_every_steps") == {2, 4}

    speed_rows = by_sweep["target_speed"]
    assert _get_values(speed_rows, "noise_std_m") == {1.0}
    assert _get_values(speed_rows, "update_every_steps") == {5}
    assert _get_values(speed_rows, "target_speed_mps") == {5.0, 15.0}


def test_error_summary_separates_update_and_between_update_samples():
    summary = _summarize_errors([0.0, 2.0, 0.0, 4.0], update_every_steps=2)

    assert summary["sample_count"] == 4
    assert summary["update_sample_count"] == 2
    assert summary["between_update_sample_count"] == 2
    assert summary["rmse_all_m"] == pytest.approx(math.sqrt(5.0))
    assert summary["rmse_at_updates_m"] == pytest.approx(0.0)
    assert summary["rmse_between_updates_m"] == pytest.approx(math.sqrt(10.0))


def test_interval_one_has_no_between_update_samples(tmp_path):
    result = run_parameter_sweeps(
        noise_stds_m=(0.0,),
        update_intervals_steps=(1,),
        target_speeds_mps=(0.0,),
        seeds=(7,),
        duration_seconds=2,
        results_dir=tmp_path / "results",
        figures_dir=tmp_path / "figures",
    )

    interval_run = None
    for row in result["runs"]:
        if row["sweep"] == "update_interval":
            interval_run = row
            break

    assert interval_run is not None
    assert interval_run["between_update_sample_count"] == 0
    assert interval_run["mean_error_between_updates_m"] is None
    assert interval_run["rmse_between_updates_m"] is None


@pytest.mark.parametrize(
    "kwargs, message",
    [
        ({"noise_stds_m": (-1.0,)}, "finite nonnegative"),
        ({"update_intervals_steps": (0,)}, "positive integers"),
        ({"target_speeds_mps": (float("nan"),)}, "finite nonnegative"),
        ({"seeds": (-1,)}, "nonnegative integer"),
        ({"seeds": (1, 1)}, "unique"),
        ({"duration_seconds": 2.5}, "integer multiple"),
    ],
)
def test_invalid_sweep_settings_are_rejected(tmp_path, kwargs, message):
    settings = {
        "noise_stds_m": (0.0,),
        "update_intervals_steps": (1,),
        "target_speeds_mps": (1.0,),
        "seeds": (0,),
        "duration_seconds": 2,
        "results_dir": tmp_path / "results",
        "figures_dir": tmp_path / "figures",
    }

    for name, value in kwargs.items():
        settings[name] = value

    with pytest.raises(ValueError, match=message):
        run_parameter_sweeps(**settings)