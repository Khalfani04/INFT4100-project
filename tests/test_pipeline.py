# Tests for FraudGuard's data pipeline and config contract.
# Run with: pytest tests/
import json
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from fraudguard_datagen import generate_transactions

MODEL_FEATURES = ["amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest", "newbalanceDest"]


def test_generate_transactions_returns_expected_columns():
    df = generate_transactions(n_rows=1_000, seed=1)
    expected = {
        "step", "type", "amount", "nameOrig", "oldbalanceOrg", "newbalanceOrig",
        "nameDest", "oldbalanceDest", "newbalanceDest", "isFraud", "isFlaggedFraud",
    }
    assert expected.issubset(set(df.columns))


def test_generate_transactions_is_reproducible():
    df1 = generate_transactions(n_rows=1_000, seed=7)
    df2 = generate_transactions(n_rows=1_000, seed=7)
    assert df1["amount"].tolist() == df2["amount"].tolist()


def test_fraud_rate_ballpark():
    df = generate_transactions(n_rows=50_000, fraud_rate=0.006, seed=11)
    observed = df["isFraud"].mean()
    # ~0.6% expected; allow sampling noise but catch a broken generator.
    assert 0.003 <= observed <= 0.010, f"fraud rate {observed:.4%} outside 0.3%-1.0%"


def test_model_features_match_deployment_config():
    config_path = PROJECT_ROOT / "data" / "deployment_config.json"
    if not config_path.exists():
        # data/ is gitignored, so it won't exist in CI -- skip there, enforce locally.
        pytest.skip("data/deployment_config.json not present (expected in CI)")
    with open(config_path) as f:
        config = json.load(f)
    assert config["model_features"] == MODEL_FEATURES
