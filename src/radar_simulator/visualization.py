
"""Interactive view of the baseline 2D radar simulation."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Button, Slider
import argparse
import math


from radar_simulator.simulation import (
    position_errors,
    sample_and_hold_measurements,
    target_position,
)


def _nonnegative_float(value):
    """Check that the number is not negative."""
    num = float(value)

    if num < 0 or not math.isfinite(num):
        raise argparse.ArgumentTypeError("must be a finite, nonnegative number")

    return num


def _positive_int(value):
    """Check for a positive integer."""
    try:
        num = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a positive integer")

    if num <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")

    return num


def _nonnegative_int(value):
    """Parse an integer seed, including zero."""
    try:
        num = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a nonnegative integer") from None
    if num < 0:
        raise argparse.ArgumentTypeError("must be a nonnegative integer")
    return num


def make_run_data(
    noise_std=1.0,
    update_interval=3,
    speed=5.0,
    duration=20,
    seed=42,
):
    """Create the simulation data."""
    times = np.arange(duration + 1)

    true_positions = []
    for t in times:
        pos = target_position((0.0, 0.0), (speed, 0.0), t)
        true_positions.append(pos)

    measurements = sample_and_hold_measurements(
        true_positions,
        update_interval,
        noise_std=noise_std,
        seed=seed,
    )

    errors = position_errors(true_positions, measurements)

    return times, true_positions, measurements, errors


def show_simulation(
    times,
    true_positions,
    measurements,
    errors,
    noise_std=1.0,
    update_interval=3,
    speed=5.0,
    seed=42,
):
    """Show the interactive radar simulation."""
    times = np.asarray(times)
    true_positions = np.asarray(true_positions)
    measurements = np.asarray(measurements)
    errors = np.asarray(errors)

    true_x = true_positions[:, 0]
    true_y = true_positions[:, 1]
    measured_x = measurements[:, 0]
    measured_y = measurements[:, 1]

    update_indices = np.arange(0, len(times), update_interval)

    fig, ax = plt.subplots(figsize=(10, 7))
    fig.subplots_adjust(bottom=0.32, top=0.83)

    ax.set_title("2D radar simulator")
    ax.set_xlabel("x position (m)")
    ax.set_ylabel("y position (m)")
    ax.grid(True, alpha=0.3)

    ax.plot(true_x, true_y, label="True path")
    ax.scatter(
        measured_x[update_indices],
        measured_y[update_indices],
        s=22,
        label="Sensor updates",
    )

    true_marker, = ax.plot([], [], "o", label="True position")
    held_marker, = ax.plot([], [], "D", markersize=8,
                           label="Held measurement")

    ax.legend(loc="upper right")

    all_x = list(true_x) + list(measured_x)
    all_y = list(true_y) + list(measured_y)

    x_min = min(all_x)
    x_max = max(all_x)
    y_min = min(all_y)
    y_max = max(all_y)

    x_padding = max(1.0, (x_max - x_min) * 0.05)
    y_padding = max(1.0, (y_max - y_min) * 0.20)

    ax.set_xlim(x_min - x_padding, x_max + x_padding)
    ax.set_ylim(y_min - y_padding, y_max + y_padding)

    fig.text(
        0.13,
        0.91,
        f"Noise SD {noise_std:g} m   |   "
        f"Update interval {update_interval} s   |   "
        f"Speed {speed:g} m/s   |   Seed {seed}",
    )

    status = fig.text(0.13, 0.22, "")

    slider_ax = fig.add_axes((0.20, 0.11, 0.57, 0.035))
    time_slider = Slider(
        slider_ax,
        "Time (s)",
        float(times[0]),
        float(times[-1]),
        valinit=float(times[0]),
        valstep=1,
    )

    button_ax = fig.add_axes((0.82, 0.09, 0.11, 0.07))
    play_button = Button(button_ax, "PLAY")

    timer = fig.canvas.new_timer(interval=250)
    playing = False

    def update_frame(value):
        index = int(value)
        held_index = index - (index % update_interval)

        true_marker.set_data([true_x[index]], [true_y[index]])
        held_marker.set_data([measured_x[index]], [measured_y[index]])

        status.set_text(
            f"Time {times[index]} s   |   "
            f"Held since {times[held_index]} s   |   "
            f"Position error {errors[index]:.2f} m"
        )

        fig.canvas.draw_idle()

    def advance_time():
        nonlocal playing

        next_time = int(time_slider.val) + 1

        if next_time <= times[-1]:
            time_slider.set_val(next_time)
        else:
            timer.stop()
            playing = False
            play_button.label.set_text("Play")

    def toggle_play(_event):
        nonlocal playing

        if not playing:
            if int(time_slider.val) >= times[-1]:
                time_slider.set_val(times[0])

            timer.start()
            playing = True
            play_button.label.set_text("Pause")
        else:
            timer.stop()
            playing = False
            play_button.label.set_text("Play")

    time_slider.on_changed(update_frame)
    play_button.on_clicked(toggle_play)
    timer.add_callback(advance_time)

    update_frame(times[0])
    plt.show()


def main():
    parser = argparse.ArgumentParser(
        description="Show the 2D radar simulation."
    )

    parser.add_argument("--noise-std", type=_nonnegative_float, default=1.0)
    parser.add_argument("--update-interval", type=_positive_int, default=3)
    parser.add_argument("--speed", type=_nonnegative_float, default=5.0)
    parser.add_argument("--duration", type=_positive_int, default=20)
    parser.add_argument("--seed", type=_nonnegative_int, default=42)

    args = parser.parse_args()

    times, true_positions, measurements, errors = make_run_data(
        args.noise_std,
        args.update_interval,
        args.speed,
        args.duration,
        args.seed,
    )

    show_simulation(
        times,
        true_positions,
        measurements,
        errors,
        noise_std=args.noise_std,
        update_interval=args.update_interval,
        speed=args.speed,
        seed=args.seed,
    )


if __name__ == "__main__":
    main()
