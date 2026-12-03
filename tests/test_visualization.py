# TODO: Add headless tests for the radar view.
import argparse

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest

from radar_simulator import visualization


def test_make_run_data_with_zero_noise():
    times, true_positions, measurements, errors = visualization.make_run_data(
        noise_std=0,
        update_interval=2,
        speed=3,
        duration=4,
        seed=7,
    )

    assert times.tolist() == [0.0, 1.0, 2.0, 3.0, 4.0]
    assert true_positions == [
        (0.0, 0.0),
        (3.0, 0.0),
        (6.0, 0.0),
        (9.0, 0.0),
        (12.0, 0.0),
    ]
    assert measurements == [
        (0.0, 0.0),
        (0.0, 0.0),
        (6.0, 0.0),
        (6.0, 0.0),
        (12.0, 0.0),
    ]
    assert errors == [0.0, 3.0, 0.0, 3.0, 0.0]


def test_make_run_data_repeats_with_same_seed():
    first = visualization.make_run_data(
        noise_std=1,
        update_interval=2,
        speed=3,
        duration=5,
        seed=11,
    )
    second = visualization.make_run_data(
        noise_std=1,
        update_interval=2,
        speed=3,
        duration=5,
        seed=11,
    )

    assert first[0].tolist() == second[0].tolist()
    assert first[1:] == second[1:]


@pytest.mark.parametrize("value", ["-1", "nan", "inf"])
def test_noise_argument_rejects_invalid_values(value):
    with pytest.raises(argparse.ArgumentTypeError):
        visualization._nonnegative_float(value)


@pytest.mark.parametrize("value", ["0", "-2"])
def test_update_interval_argument_must_be_positive(value):
    with pytest.raises(argparse.ArgumentTypeError):
        visualization._positive_int(value)


def test_cli_rejects_negative_seed(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["visualization", "--seed", "-1"])
    with pytest.raises(SystemExit) as error:
        visualization.main()
    assert error.value.code == 2
    assert "argument --seed: must be a nonnegative integer" in capsys.readouterr().err


def test_show_simulation_builds_plot_without_opening_window(monkeypatch):
    times, true_positions, measurements, errors = visualization.make_run_data(
        noise_std=0,
        update_interval=2,
        speed=3,
        duration=4,
        seed=7,
    )
    show_called = []
    monkeypatch.setattr(visualization.plt, "show", lambda: show_called.append(True))

    try:
        visualization.show_simulation(
            times,
            true_positions,
            measurements,
            errors,
            noise_std=0,
            update_interval=2,
            speed=3,
            seed=7,
        )

        assert show_called == [True]
        assert plt.get_fignums()
    finally:
        plt.close("all")
