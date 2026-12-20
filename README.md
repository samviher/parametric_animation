# Parametric Curve Animation

## Project Overview

This project investigates how varying a frequency parameter affects the geometric structure and evolution of a two-dimensional parametric curve. The simulation and animation are performed on the University of Michigan Great Lakes high-performance computing cluster using Python and SLURM.

## Scientific Question

How does continuously increasing the frequency parameter b affect the shape and geometric structure of a two-dimensional parametric curve?

## Mathematical Model

The parametric equations are:

- x(t) = cos(t) + cos(bt)
- y(t) = sin(t) + sin(bt)

The parameter t ranges from 0 to 2π, while b increases linearly from 1 to 10.

The full simulation generates 2,000 frames with 5,000 coordinate points per frame, producing a total of 10 million coordinate pairs.

The resulting animation is rendered at 30 frames per second with a resolution of 1200 × 1200 pixels and a duration of approximately 66.7 seconds.

## Implementation

NumPy calculates the coordinates of each parametric curve. Python's ProcessPoolExecutor distributes frame calculations across multiple CPU workers. Individual frames are saved as compressed-format-compatible NumPy NPZ files containing the x coordinates, y coordinates, and corresponding b value.

Matplotlib renders the frames, and FFmpeg encodes the resulting MP4 animation.

## Repository Structure

| File | Description |
|---|---|
| simulation.py | Calculates and saves parametric curve frames |
| animation.py | Generates the MP4 animation |
| test_simulation.py | Automated correctness tests |
| job.slurm | Production simulation batch script |
| animation.slurm | Production animation batch script |
| test.slurm | Pytest batch script |
| small_test.slurm | Small-scale simulation and animation |
| environment.yml | Software environment specification |
| .gitignore | Excludes generated data and environment files |
| README.md | Project documentation |

## Software Environment

The project uses Python 3.13.2 and the following primary packages:

- NumPy 2.5.5
- Matplotlib 3.11.2
- imageio-ffmpeg 0.8.2
- pytest 9.2.0

All installed package versions are recorded in environment.yml.

### Recreating the Environment

Using Conda:

```bash
conda env create -f environment.yml
conda activate parametric_animation
```

The original Great Lakes runs used the following module and Python virtual environment:

```bash
module load python/3.13.2
source ~/curve_env/bin/activate
```

The included SLURM scripts use this virtual environment. Users recreating the environment through Conda should adjust the activation commands accordingly.

The environment specification was generated from the working environment's installed package versions. Independent recreation using Conda has not yet been verified.

## Running the Tests

Submit the automated testing job on Great Lakes:

```bash
sbatch test.slurm
```

The project includes five pytest tests:

1. Verification of coordinate array dimensions.
2. Verification of initial and final parameter values.
3. Comparison against an analytical solution.
4. Verification of mathematical coordinate bounds.
5. Verification of saved frame data.

The SLURM testing job (1612703) completed successfully with exit code 0.

## Scientific Validation

When b = 1, the parametric equations simplify to:

- x(t) = 2cos(t)
- y(t) = 2sin(t)

Consequently:

x² + y² = 4

This represents a circle with radius 2 centered at the origin.

The analytical pytest test compares the calculated coordinates against this known solution using NumPy's numerical comparison functions with a small absolute tolerance.

This provides mathematical evidence of correctness rather than simply demonstrating successful program execution.

## Small-Scale Test

Submit the small-scale test using:

```bash
sbatch small_test.slurm
```

The small-scale test generates 100 frames with 500 coordinate points per frame and produces a separate test animation.

| Metric | Result |
|---|---:|
| Job ID | 1613854 |
| CPU cores | 4 |
| Simulation runtime | 0.222 seconds |
| Animation runtime | 8.660 seconds |
| Total wall-clock time | 9 seconds |
| Memory utilization | 479.57 MB |
| CPU efficiency | 33.33% |

Both the simulation and animation completed successfully.

This small-scale test was performed after the initial production runs to verify the configurable workflow and inform future resource requests. The recommended execution order is to perform this test before submitting production jobs.

## Running the Full Simulation

Submit the simulation:

```bash
sbatch job.slurm
```

Monitor the job:

```bash
squeue -u $USER
```

After the simulation finishes successfully, submit the animation:

```bash
sbatch animation.slurm
```

The final output is saved as parametric_animation.mp4.

## Production Results

Both production jobs completed successfully on Great Lakes.

| Metric | Simulation | Animation |
|---|---:|---:|
| Job ID | 1610499 | 1610796 |
| CPU cores | 8 | 4 |
| Wall-clock time | 5 seconds | 151 seconds |
| CPU efficiency | 12.50% | 34.27% |
| Requested memory | 4 GB | 4 GB |
| Memory utilized | 234.85 MB | 694.12 MB |
| Memory efficiency | 5.73% | 16.95% |

The combined wall-clock execution time was 156 seconds.

Animation rendering accounted for approximately 97% of the total runtime, making it the primary computational bottleneck.

## Resource Efficiency

Resource utilization was evaluated using the Great Lakes seff and sacct commands.

```bash
seff 1610499
seff 1610796
sacct -j 1610499,1610796 --format=JobID,State,Elapsed,AllocCPUS,MaxRSS,ReqMem
```

The original production jobs requested more resources than necessary. Based on measured utilization, the batch scripts were subsequently adjusted to reduce resource allocations.

| Resource | Simulation | Animation |
|---|---:|---:|
| CPU cores | 2 | 2 |
| Memory | 512 MB | 1 GB |
| Time limit | 1 minute | 5 minutes |

These revised allocations are recommendations based on measured resource usage and have not been independently benchmarked.

## Data Management

Generated simulation frames, MP4 animations, Python cache files, and virtual environment directories are excluded from version control using .gitignore.

All generated results can be recreated using the provided source code, environment specification, and SLURM scripts.

## Conclusion

The project successfully calculates and animates a continuously changing two-dimensional parametric curve. As the frequency parameter increases, the relationship between the two trigonometric components produces changing geometric patterns.

Analytical validation and automated testing provide evidence of numerical correctness. Resource measurements demonstrate that animation rendering is considerably more computationally expensive than calculating the coordinates for this workload.

## References and Acknowledgments

- NumPy documentation: https://numpy.org/doc/
- Matplotlib documentation: https://matplotlib.org/stable/
- Python documentation: https://docs.python.org/3/
- pytest documentation: https://docs.pytest.org/
- FFmpeg documentation: https://ffmpeg.org/documentation.html
- imageio-ffmpeg: https://github.com/imageio/imageio-ffmpeg
- University of Michigan Advanced Research Computing: https://arc.umich.edu/greatlakes/
- OpenAI ChatGPT: https://chatgpt.com/

ChatGPT was used to assist with Python implementation, parallel processing, animation generation, SLURM configuration, automated testing, resource efficiency interpretation, and project documentation.
