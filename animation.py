
import numpy as np
import matplotlib

matplotlib.use("Agg")

import imageio_ffmpeg

matplotlib.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter

import os

# Simulation parameters
N_FRAMES = int(os.environ.get("N_FRAMES", "2000"))
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "frames")

# Set up graph
fig, ax = plt.subplots(figsize=(8, 8))

ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-2.5, 2.5)

ax.set_aspect("equal")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.grid(True)

line, = ax.plot([], [], lw=1.0)

# Display current b value
b_text = ax.text(
    0.05, 0.95, "",
    transform=ax.transAxes
)

# Initialize animation
def init():
    line.set_data([], [])
    b_text.set_text("")
    return line, b_text

# Update animation
def update(frame):

    filename = f"{OUTPUT_DIR}/frame_{frame:04d}.npz"

    data = np.load(filename)

    x = data["x"]
    y = data["y"]
    b = data["b"]

    line.set_data(x, y)

    b_text.set_text(f"b = {b:.3f}")

    data.close()

    return line, b_text

# Generate animation
animation = FuncAnimation(
    fig,
    update,
    frames=N_FRAMES,
    init_func=init,
    interval=1000/30,
    blit=True
)

# Save MP4
writer = FFMpegWriter(
    fps=30,
    bitrate=5000
)

animation.save(
    os.environ.get("VIDEO_FILE", "parametric_animation.mp4"),
    writer=writer,
    dpi=150
)

plt.close(fig)

print("Animation successfully saved!")
