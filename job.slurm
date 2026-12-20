#!/bin/bash
#SBATCH --job-name=parametric_frames
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=4G
#SBATCH --time=00:10:00
#SBATCH --partition=standard
#SBATCH --output=simulation_%j.log
#SBATCH --account=compfor203f26s001_class

module load python/3.13.2
source ~/curve_env/bin/activate

export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export BLIS_NUM_THREADS=1

python simulation.py
