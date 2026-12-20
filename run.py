#!/usr/bin/env python3
"""Reproducible CSV implementation for VLSI Task 02: Specify Logic."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "practice-data.csv"
TRUTH_OUT = ROOT / "truth_table_working.csv"
VALIDATION_OUT = ROOT / "validation.csv"

REQUIRED = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
LOGIC_INPUTS = ["reset", "enable", "input_a", "input_b"]
ALLOWED = {0, 1}


def load_and_validate(frame: pd.DataFrame) -> pd.DataFrame:
    missing = [col for col in REQUIRED if col not in frame.columns]
    if missing:
        raise ValueError("Missing required column(s): " + ", ".join(missing))
    if frame.empty:
        raise ValueError("Input contains no records.")
    result = frame.copy()
    for col in LOGIC_INPUTS + ["expected_output"]:
        numeric = pd.to_numeric(result[col], errors="coerce")
        if numeric.isna().any():
            raise ValueError(f"Missing or non-numeric value in {col}.")
        if not numeric.isin(ALLOWED).all():
            bad = sorted(set(numeric[~numeric.isin(ALLOWED)].tolist()))
            raise ValueError(f"Non-binary value(s) in {col}: {bad}")
        result[col] = numeric.astype(int)
    if result["case_id"].isna().any():
        raise ValueError("Missing case_id value.")
    return result


def specify_output(frame: pd.DataFrame) -> pd.Series:
    return (
        (frame["reset"] == 0)
        & (frame["enable"] == 1)
        & (frame["input_a"] == 1)
        & (frame["input_b"] == 1)
    ).astype(int)


def run_validation(clean: pd.DataFrame) -> pd.DataFrame:
    rows = []

    # V01: Normal valid case T08
    normal = clean.loc[clean["case_id"].astype(str) == "T08"]
    y = int(specify_output(normal).iloc[0])
    rows.append({
        "test_id": "V01",
        "scenario": "Normal valid case T08",
        "expected_result": "Y=1",
        "observed_result": f"Y={y}",
        "status": "PASS" if y == 1 else "FAIL",
        "evidence": "T08 inputs: reset=0, enable=1, input_a=1, input_b=1."
    })

    # V02: Missing input column
    try:
        load_and_validate(clean.drop(columns=["input_b"]))
        observed, status = "Accepted missing input_b", "FAIL"
    except ValueError as exc:
        observed, status = f"Rejected: {exc}", "PASS"
    rows.append({
        "test_id": "V02",
        "scenario": "Missing-input case",
        "expected_result": "Reject missing input_b",
        "observed_result": observed,
        "status": status,
        "evidence": "Validation function called after removing input_b column."
    })

    # V03: Non-binary value
    try:
        malformed = clean.copy()
        malformed.loc[malformed.index[0], "input_a"] = 2
        load_and_validate(malformed)
        observed, status = "Accepted input_a=2", "FAIL"
    except ValueError as exc:
        observed, status = f"Rejected: {exc}", "PASS"
    rows.append({
        "test_id": "V03",
        "scenario": "Constraint violation: input_a=2",
        "expected_result": "Reject non-binary value",
        "observed_result": observed,
        "status": status,
        "evidence": "Binary constraint is {0,1}; test injects value 2."
    })

    # V04: Full dataset check
    calculated = specify_output(clean)
    mismatches = clean.loc[calculated != clean["expected_output"], "case_id"].astype(str).tolist()
    passed = len(mismatches) == 0
    rows.append({
        "test_id": "V04",
        "scenario": "All supplied records",
        "expected_result": "All 16 computed outputs match expected_output",
        "observed_result": f"{len(clean)} records checked; 0 mismatches" if passed else f"mismatches: {mismatches}",
        "status": "PASS" if passed else "FAIL",
        "evidence": "Computed Boolean output compared row-by-row with expected_output."
    })
    return pd.DataFrame(rows)


def main():
    raw = pd.read_csv(INPUT)
    clean = load_and_validate(raw)
    calculated = specify_output(clean)

    output = clean.copy()
    output["computed_output"] = calculated
    output["matches_expected"] = calculated == clean["expected_output"]
    output.to_csv(TRUTH_OUT, index=False)

    validation = run_validation(clean)
    validation.to_csv(VALIDATION_OUT, index=False)

    print(f"Input records: {len(clean)}")
    print(f"Truth table written: {TRUTH_OUT.name}")
    print(f"Validation evidence written: {VALIDATION_OUT.name}")
    print(validation[["test_id", "status", "observed_result"]].to_string(index=False))


if __name__ == "__main__":
    main()
