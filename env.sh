#!/usr/bin/env bash

cd "$HOME/aiops-lab"

export PATH="$HOME/aiops-lab/bin:$HOME/.local/bin:$PATH"

source "$HOME/aiops-lab/.venv/bin/activate"

export MLFLOW_TRACKING_URI=http://127.0.0.1:5000
export UV_SYSTEM_CERTS=true

export OMP_NUM_THREADS=2
export OPENBLAS_NUM_THREADS=2
export MKL_NUM_THREADS=2
export NUMEXPR_NUM_THREADS=2
