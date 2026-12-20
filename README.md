# VLSI Design Internship — Task 02: Specify Logic

## Project Objective
This is a **simulated digital controller** exercise based on the supplied fictional practice data. The required deliverable is a truth table, with documented clock/reset assumptions, reproducible validation evidence, and waveform verification.

## Files in This Repository
All files are placed directly at the root level for easy review:
- `README.md` — project overview, truth table, assumptions, and reproduction steps.
- `practice-data.csv` — unchanged supplied practice input (16 records).
- `data-dictionary.csv` — field definitions, types, allowed values, and units.
- `truth_table_working.csv` — generated truth table and computed output for every row.
- `validation.csv` — validation evidence (normal, missing-input, non-binary, and full dataset checks).
- `run.py` — Python implementation for validation and output generation.
- `tb.v` — Verilog testbench for simulation verification.
- `waveform.png` — verified timing waveform diagram.

## Specified Logic
`Y = NOT(reset) AND enable AND input_a AND input_b`
Equivalent notation: `Y = ~reset & enable & input_a & input_b`

- `reset`: Active-high dominant reset (`1` forces `Y = 0`).
- `enable`: Controller enable.
- `input_a`, `input_b`: One-bit logic inputs.
- `Y`: Controller output (`1` only when `reset=0, enable=1, input_a=1, input_b=1`).

## Truth Table
| case_id | reset | enable | input_a | input_b | Y |
| :--- | :---: | :---: | :---: | :---: | :---: |
| T01 | 0 | 0 | 0 | 0 | 0 |
| T02 | 0 | 0 | 0 | 1 | 0 |
| T03 | 0 | 0 | 1 | 0 | 0 |
| T04 | 0 | 0 | 1 | 1 | 0 |
| T05 | 0 | 1 | 0 | 0 | 0 |
| T06 | 0 | 1 | 0 | 1 | 0 |
| T07 | 0 | 1 | 1 | 0 | 0 |
| T08 | 0 | 1 | 1 | 1 | 1 |
| T09 | 1 | 0 | 0 | 0 | 0 |
| T10 | 1 | 0 | 0 | 1 | 0 |
| T11 | 1 | 0 | 1 | 0 | 0 |
| T12 | 1 | 0 | 1 | 1 | 0 |
| T13 | 1 | 1 | 0 | 0 | 0 |
| T14 | 1 | 1 | 0 | 1 | 0 |
| T15 | 1 | 1 | 1 | 0 | 0 |
| T16 | 1 | 1 | 1 | 1 | 0 |

## Clock and Reset Assumptions
1. The supplied dataset has no clock field and no state/history field; therefore, the logic specification is **combinational**.
2. `reset` is active-high and dominant: whenever `reset=1`, `Y=0` regardless of other inputs.
3. For timing waveform verification (`waveform.png`), a 10 ns clock cycle steps through all 16 combinations (T01–T16) across 0–160 ns.
4. All logic inputs are strictly binary (`0` or `1`). Missing or non-binary values are rejected.

## Reproduction
```bash
python3 run.py
```
Requires Python 3 and `pandas`.
