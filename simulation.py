
import numpy as np


import time


from concurrent.futures import ProcessPoolExecutor
import os


# Simulation parameters
N_FRAMES = int(os.environ.get("N_FRAMES", "2000"))
N_POINTS = int(os.environ.get("N_POINTS", "5000"))
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "frames")

T_MAX = 2 * np.pi

B_MIN = 1
B_MAX = 10


# Number of CPU workers allocated by SLURM
N_WORKERS = int(os.environ.get("SLURM_CPUS_PER_TASK", "1"))


# Mathematical computation

def calculate_frame(frame):

    #Generate t vals
    t = np.linspace(0, T_MAX, N_POINTS)

    #Generate B for frame
    b = B_MIN + (frame / (N_FRAMES - 1)) * (B_MAX - B_MIN)


    x = np.cos(t) + np.cos(b*t)
    y = np.sin(t) + np.sin(b*t)

    

    return x,y,b

def save_frame(frame):
    x, y, b = calculate_frame(frame)

    np.savez(
        f"{OUTPUT_DIR}/frame_{frame:04d}.npz",
        x=x,
        y=y,
        b=b
    )

def validate_results():
    test_frames = [0, N_FRAMES // 2, N_FRAMES - 1]

    serial_results = [
        calculate_frame(frame)
        for frame in test_frames
    ]

    with ProcessPoolExecutor(max_workers=N_WORKERS) as executor:
        parallel_results = list(
            executor.map(calculate_frame, test_frames)
        )

    for serial, parallel in zip(serial_results, parallel_results):
        if not np.allclose(serial[0], parallel[0], rtol=1e-9, atol=1e-12):
            return False

        if not np.allclose(serial[1], parallel[1], rtol=1e-9, atol=1e-12):
            return False

        if not np.isclose(serial[2], parallel[2]):
            return False

    return True

# Main computation

def run_simulation():
    total_start = time.perf_counter()

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print(f"Number of workers: {N_WORKERS}")
    print(f"Number of frames: {N_FRAMES}")
    print(f"Points per frame: {N_POINTS}")

    if N_WORKERS == 1:
        for frame in range(N_FRAMES):
            save_frame(frame)

    else:
        with ProcessPoolExecutor(max_workers=N_WORKERS) as executor:
            list(executor.map(save_frame, range(N_FRAMES)))

    total_end = time.perf_counter()

    total_time = total_end - total_start

    print(f"Total runtime: {total_time:.6f} seconds")
    print(f"Saved {N_FRAMES} frames to {OUTPUT_DIR}/")

if __name__ == "__main__":
    run_simulation()
