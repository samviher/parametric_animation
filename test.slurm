#!/bin/bash
#SBATCH --job-name=parametric_tests
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
#SBATCH --time=00:05:00
#SBATCH --partition=standard
#SBATCH --output=pytest_%j.log
#SBATCH --account=compfor203f26s001_class

set -e

module load python/3.13.2
source ~/curve_env/bin/activate

export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export BLIS_NUM_THREADS=1

module list

python -m pytest test_simulation.py -v

