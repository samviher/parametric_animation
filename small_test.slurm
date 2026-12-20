#!/bin/bash
#SBATCH --job-name=parametric_small_test
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=2G
#SBATCH --time=00:05:00
#SBATCH --partition=standard
#SBATCH --output=small_test_%j.log
#SBATCH --account=compfor203f26s001_class

set -e

module load python/3.13.2
source ~/curve_env/bin/activate

export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export BLIS_NUM_THREADS=1

export N_FRAMES=100
export N_POINTS=500
export OUTPUT_DIR=test_frames
export VIDEO_FILE=test_animation.mp4

echo "Starting small simulation"
time python simulation.py

echo "Starting small animation"
time python animation.py

echo "Small test completed successfully"
