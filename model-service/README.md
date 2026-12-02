# Model service

Python 3.11 service responsible for data preparation, training, evaluation,
model artifact loading, and image inference.

The first implementation increment will contain:

1. A licensed public dataset and frozen splits.
2. A CPU-compatible baseline and reproducible seed.
3. Train, validation, and test commands.
4. A versioned artifact containing preprocessing metadata.
5. FastAPI health, readiness, and inference endpoints.

Dependencies and commands will be kept in this directory so ML libraries do
not conflict with ROS environments used later in the roadmap.

## Local setup

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

Implementation and test commands will be added with the corresponding
functional increment.
