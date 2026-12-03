"""Run repeatable one-factor-at-a-time radar simulation sweeps."""

from __future__ import annotations

import csv
import math
from numbers import Integral, Real
from pathlib import Path
from statistics import mean, stdev

from radar_simulator.simulation import (
    position_errors,
    sample_and_hold_measurements,
    target_position,
)


DEFAULT_NOISE_STDS_M = (0.0, 1.0, 2.0, 5.0)
DEFAULT_UPDATE_INTERVALS_STEPS = (1, 2, 5, 10)
DEFAULT_TARGET_SPEEDS_MPS = (0.0, 5.0, 10.0, 20.0)
DEFAULT_SEEDS = tuple(range(30))
DEFAULT_DURATION_SECONDS = 100.0
DEFAULT_TIME_STEP_SECONDS = 1.0

_METRICS = (
    ("rmse_all_m", "RMSE, all steps (m)"),
    ("rmse_at_updates_m", "RMSE, update steps (m)"),
    ("rmse_between_updates_m", "RMSE, between-update steps (m)"),
)


def run_parameter_sweeps(
    *,
    noise_stds_m=DEFAULT_NOISE_STDS_M,
    update_intervals_steps=DEFAULT_UPDATE_INTERVALS_STEPS,
    target_speeds_mps=DEFAULT_TARGET_SPEEDS_MPS,
    seeds=DEFAULT_SEEDS,
    duration_seconds=DEFAULT_DURATION_SECONDS,
    time_step_seconds=DEFAULT_TIME_STEP_SECONDS,
    results_dir="results",
    figures_dir="paper/figures",
):
    """Run the three sweeps and save each run, summaries, and plots.

    The factors are varied one at a time. Noisy conditions are repeated for
    each seed. The time grid includes the start and end of the requested run.
    """
    noise_stds_m = _finite_nonnegative_values(noise_stds_m, "noise_stds_m")
    update_intervals_steps = _positive_integers(
        update_intervals_steps, "update_intervals_steps"
    )
    target_speeds_mps = _finite_nonnegative_values(
        target_speeds_mps, "target_speeds_mps"
    )
    seeds = _seeds(seeds)
    duration_seconds = _finite_positive(duration_seconds, "duration_seconds")
    time_step_seconds = _finite_positive(time_step_seconds, "time_step_seconds")

    step_ratio = duration_seconds / time_step_seconds
    number_of_intervals = round(step_ratio)
    if not math.isclose(step_ratio, number_of_intervals, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError(
            "duration_seconds must be an integer multiple of time_step_seconds"
        )

    times = []
    for index in range(number_of_intervals + 1):
        times.append(index * time_step_seconds)

    conditions = _sweep_conditions(
        noise_stds_m,
        update_intervals_steps,
        target_speeds_mps,
    )

    run_rows = []
    for condition in conditions:
        true_positions = []
        for time in times:
            position = target_position(
                (0.0, 0.0),
                (condition["target_speed_mps"], 0.0),
                time,
            )
            true_positions.append(position)

        for seed in seeds:
            measured_positions = sample_and_hold_measurements(
                true_positions,
                condition["update_every_steps"],
                noise_std=condition["noise_std_m"],
                seed=seed,
            )
            errors = position_errors(true_positions, measured_positions)
            error_summary = _summarize_errors(
                errors, condition["update_every_steps"]
            )

            row = {
                "sweep": condition["sweep"],
                "varied_parameter": condition["varied_parameter"],
                "value": condition["value"],
                "value_unit": condition["value_unit"],
                "noise_std_m": condition["noise_std_m"],
                "update_every_steps": condition["update_every_steps"],
                "target_speed_mps": condition["target_speed_mps"],
                "duration_seconds": duration_seconds,
                "time_step_seconds": time_step_seconds,
                "seed": seed,
            }
            row.update(error_summary)
            run_rows.append(row)

    summary_rows = _aggregate_runs(run_rows)

    results_path = Path(results_dir)
    figures_path = Path(figures_dir)
    results_path.mkdir(parents=True, exist_ok=True)
    figures_path.mkdir(parents=True, exist_ok=True)

    _write_csv(run_rows, results_path / "parameter_sweep_runs.csv")
    _write_csv(summary_rows, results_path / "parameter_sweep_summary.csv")
    _write_sweep_plots(summary_rows, figures_path)

    return {"runs": run_rows, "summaries": summary_rows}


def _finite_nonnegative_values(values, name):
    values = tuple(values)
    if not values:
        raise ValueError(f"{name} must contain at least one value")

    converted = []
    for value in values:
        if isinstance(value, bool):
            raise ValueError(f"{name} must contain finite nonnegative numbers")
        if not isinstance(value, Real):
            raise ValueError(f"{name} must contain finite nonnegative numbers")

        number = float(value)
        if not math.isfinite(number):
            raise ValueError(f"{name} must contain finite nonnegative numbers")
        if number < 0:
            raise ValueError(f"{name} must contain finite nonnegative numbers")
        converted.append(number)

    return tuple(converted)


def _positive_integers(values, name):
    values = tuple(values)
    if not values:
        raise ValueError(f"{name} must contain at least one value")

    converted = []
    for value in values:
        if isinstance(value, bool):
            raise ValueError(f"{name} must contain positive integers")
        if not isinstance(value, Integral):
            raise ValueError(f"{name} must contain positive integers")
        if value < 1:
            raise ValueError(f"{name} must contain positive integers")
        converted.append(int(value))

    return tuple(converted)


def _seeds(values):
    values = tuple(values)
    if not values:
        raise ValueError("seeds must contain at least one nonnegative integer")

    converted = []
    for value in values:
        if isinstance(value, bool):
            raise ValueError("seeds must contain nonnegative integers")
        if not isinstance(value, Integral):
            raise ValueError("seeds must contain nonnegative integers")
        if value < 0:
            raise ValueError("seeds must contain nonnegative integers")
        converted.append(int(value))

    if len(set(converted)) != len(converted):
        raise ValueError("seeds must be unique")
    return tuple(converted)


def _finite_positive(value, name):
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a finite positive number")
    if not isinstance(value, Real):
        raise ValueError(f"{name} must be a finite positive number")

    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be a finite positive number")
    if number <= 0:
        raise ValueError(f"{name} must be a finite positive number")
    return number


def _sweep_conditions(noise_stds_m, update_intervals_steps, target_speeds_mps):
    """Build the conditions while keeping the other factors fixed."""
    conditions = []

    for value in noise_stds_m:
        conditions.append(
            {
                "sweep": "measurement_noise",
                "varied_parameter": "noise_std_m",
                "value": value,
                "value_unit": "m",
                "noise_std_m": value,
                "update_every_steps": 5,
                "target_speed_mps": 10.0,
            }
        )

    for value in update_intervals_steps:
        conditions.append(
            {
                "sweep": "update_interval",
                "varied_parameter": "update_every_steps",
                "value": value,
                "value_unit": "steps",
                "noise_std_m": 1.0,
                "update_every_steps": value,
                "target_speed_mps": 10.0,
            }
        )

    for value in target_speeds_mps:
        conditions.append(
            {
                "sweep": "target_speed",
                "varied_parameter": "target_speed_mps",
                "value": value,
                "value_unit": "m/s",
                "noise_std_m": 1.0,
                "update_every_steps": 5,
                "target_speed_mps": value,
            }
        )

    return conditions


def _summarize_errors(errors, update_every_steps):
    update_errors = []
    between_errors = []

    for index, error in enumerate(errors):
        if index % update_every_steps == 0:
            update_errors.append(error)
        else:
            between_errors.append(error)

    summary = {
        "sample_count": len(errors),
        "update_sample_count": len(update_errors),
        "between_update_sample_count": len(between_errors),
    }
    summary.update(_error_metrics("all", errors))
    summary.update(_error_metrics("at_updates", update_errors))
    summary.update(_error_metrics("between_updates", between_errors))
    return summary


def _error_metrics(label, errors):
    if len(errors) == 0:
        return {
            f"mean_error_{label}_m": None,
            f"rmse_{label}_m": None,
        }

    average_error = mean(errors)
    squared_errors = []
    for error in errors:
        squared_errors.append(error * error)

    return {
        f"mean_error_{label}_m": average_error,
        f"rmse_{label}_m": math.sqrt(mean(squared_errors)),
    }


def _aggregate_runs(run_rows):
    grouped = {}
    for row in run_rows:
        key = (row["sweep"], row["value"])
        if key not in grouped:
            grouped[key] = []
        grouped[key].append(row)

    summaries = []
    for (sweep, value), rows in grouped.items():
        first = rows[0]
        summary = {
            "sweep": sweep,
            "varied_parameter": first["varied_parameter"],
            "value": value,
            "value_unit": first["value_unit"],
            "noise_std_m": first["noise_std_m"],
            "update_every_steps": first["update_every_steps"],
            "target_speed_mps": first["target_speed_mps"],
            "duration_seconds": first["duration_seconds"],
            "time_step_seconds": first["time_step_seconds"],
            "repetitions": len(rows),
        }

        seed_list = []
        for row in rows:
            seed_list.append(str(row["seed"]))
        summary["seeds"] = ";".join(seed_list)

        for metric, _label in _METRICS:
            values = []
            for row in rows:
                if row[metric] is not None:
                    values.append(row[metric])

            if len(values) == 0:
                summary[f"mean_{metric}"] = None
                summary[f"sd_{metric}"] = None
            elif len(values) == 1:
                summary[f"mean_{metric}"] = values[0]
                summary[f"sd_{metric}"] = 0.0
            else:
                summary[f"mean_{metric}"] = mean(values)
                summary[f"sd_{metric}"] = stdev(values)

        summaries.append(summary)

    return summaries


def _write_csv(rows, path):
    if len(rows) == 0:
        raise ValueError("cannot write an empty result table")

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _write_sweep_plots(summary_rows, figures_dir):
    import matplotlib.pyplot as plt

    plot_specs = [
        (
            "measurement_noise",
            "Measurement noise standard deviation (m)",
            "noise_sweep.png",
        ),
        (
            "update_interval",
            "Sensor update interval (steps)",
            "update_interval_sweep.png",
        ),
        ("target_speed", "Target speed (m/s)", "target_speed_sweep.png"),
    ]

    for sweep, x_label, filename in plot_specs:
        rows = []
        for row in summary_rows:
            if row["sweep"] == sweep:
                rows.append(row)
        rows.sort(key=lambda row: row["value"])

        figure, axis = plt.subplots(figsize=(7, 4.5))
        x_values = []
        for row in rows:
            x_values.append(row["value"])

        for metric, label in _METRICS:
            y_values = []
            y_errors = []
            for row in rows:
                average_rmse = row[f"mean_{metric}"]
                spread = row[f"sd_{metric}"]
                if average_rmse is None:
                    y_values.append(float("nan"))
                else:
                    y_values.append(average_rmse)
                if spread is None:
                    y_errors.append(0.0)
                else:
                    y_errors.append(spread)

            axis.errorbar(
                x_values,
                y_values,
                yerr=y_errors,
                marker="o",
                capsize=3,
                label=label,
            )

        axis.set_title(f"Position error by {sweep.replace('_', ' ')}")
        axis.set_xlabel(x_label)
        axis.set_ylabel("RMSE (m); error bars show SD across seeds")
        axis.grid(True, alpha=0.3)
        axis.legend()
        figure.tight_layout()
        figure.savefig(figures_dir / filename, dpi=160, bbox_inches="tight")
        plt.close(figure)


def main():
    """Run the default sweeps from the repository root."""
    results = run_parameter_sweeps()
    print(
        f"Completed {len(results['runs'])} seeded runs across "
        f"{len(results['summaries'])} sweep conditions."
    )
    print("Raw and summary CSV files are in results/.")
    print("Sweep plots are in paper/figures/.")


if __name__ == "__main__":
    main()