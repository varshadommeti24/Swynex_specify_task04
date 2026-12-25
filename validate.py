import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "practice-data-original.csv")

def model(r):
    vals = [r["reset"], r["enable"], r["input_a"], r["input_b"]]
    if any(pd.isna(v) for v in vals):
        raise ValueError("REJECTED_MISSING_INPUT")
    if any(int(v) not in (0, 1) for v in vals):
        raise ValueError("REJECTED_OUT_OF_RANGE")
    return int((int(r["reset"]) == 0) and int(r["enable"]) == 1
               and int(r["input_a"]) == 1 and int(r["input_b"]) == 1)

df["observed_output_reference_model"] = df.apply(model, axis=1)
df["match"] = df["expected_output"].astype(int) == df["observed_output_reference_model"]
assert df["match"].all(), "One or more supplied rows did not match the inferred rule."

# Negative/input-integrity checks
try:
    model(pd.Series({"reset": 0, "enable": 1, "input_a": 1, "input_b": None}))
    raise AssertionError("Missing input was not rejected")
except ValueError as e:
    assert str(e) == "REJECTED_MISSING_INPUT"

try:
    model(pd.Series({"reset": 0, "enable": 1, "input_a": 2, "input_b": 1}))
    raise AssertionError("Out-of-range input was not rejected")
except ValueError as e:
    assert str(e) == "REJECTED_OUT_OF_RANGE"

df.to_csv(ROOT / "data" / "practice-results.csv", index=False)
print(f"PASS: {len(df)} supplied rows match the reconstructed reference model.")
print("PASS: missing-input case rejected.")
print("PASS: non-binary constraint violation rejected.")
