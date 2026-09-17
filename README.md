# FraudGuard — INFT 41000 Course Project

Fraud detection on a synthetic mobile-money dataset. One running project
across all 10 weeks of INFT 41000 (Durham College).

## Structure

| Path | Purpose |
|---|---|
| `Notebooks/` | One notebook per week |
| `src/` | Shared modules imported by every notebook (e.g. `fraudguard_datagen.py`) |
| `data/` | Generated datasets — git-ignored, regenerate by running the notebook |
| `models/` | Trained model artifacts — git-ignored |
| `requirements.txt` | Cumulative dependencies for all weeks |

## Setup

1. Open this folder in VS Code (`File > Open Folder`).
2. Create the virtual environment: Command Palette →
   **Python: Create Environment** → **Venv** → Python 3.12 → tick
   `requirements.txt`.
3. Open a notebook and select the `.venv` kernel.
4. Run the setup cell at the top first — it locates the project root and wires
   up `DATA_DIR`, `MODELS_DIR`, and imports from `src/`.

## Notes

- `data/` and `models/` are intentionally excluded from git: they are large and
  fully regenerable. Proper data/model versioning comes in Week 9 (MLflow).
- The dataset is synthetic by design — no real financial data.
- Runs are seeded (`RANDOM_SEED = 42`), so results reproduce exactly.

## Progress

- **Week 1** — baseline fraud model, production gap analysis, git/GitHub setup.
