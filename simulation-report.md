# Simulation Report — Task 04: Document Timing and Results

## 1. Project scope
This report documents a simulated digital-controller practice case using the supplied
synthetic input. It does not represent a real client engagement.

## 2. Input data
The supplied practice file contains 16 records and 6 fields:
`case_id`, `reset`, `enable`, `input_a`, `input_b`, `expected_output`.
The original file is preserved under `data/practice-data-original.csv`. Field meanings
are preserved in `data/data-dictionary-original.csv`.

## 3. Reconstructed baseline
The supplied truth table asserts output only for T08 (`reset=0`, `enable=1`,
`input_a=1`, `input_b=1`). Across all 16 rows, the inferred combinational expression is:

`output_y = (~reset) & enable & input_a & input_b`

Assumptions:
- `reset` is interpreted as active-high inhibit.
- Inputs are binary and stable while the output is evaluated.
- The function is combinational because the supplied data contains no clock field.
- No clock period, setup/hold time, propagation delay, or physical timing values are supplied.

## 4. Timing and waveform notes
The conceptual waveform in `evidence/conceptual-waveform.png` illustrates input changes
and the corresponding logical output. It uses illustrative time positions only. It is
not a measured timing diagram and does not establish propagation delay or physical
timing closure. For a real timing analysis, a clock/constraint specification and
technology/library timing data would be required.

## 5. Validation summary
- All 16 supplied rows were checked against the reconstructed Python reference model.
- Normal case: T08 produces output 1.
- Missing-input case: incomplete input is rejected rather than silently replaced.
- Constraint case: `input_a=2` is rejected because inputs are constrained to 0 or 1.

Detailed evidence is in `evidence/validation-log.txt`; machine-readable results are in
`data/practice-results.csv` and `data/validation-results.csv`.

## 6. Tooling and reproducibility
Python reference checks: run `python scripts/validate.py` with Python 3 and pandas.
HDL baseline and testbench are provided in `rtl/`. They can be added to a Vivado project
and simulated with `tb_digital_controller` as the simulation top.

## 7. Results and limitations
The reference model matches all 16 supplied expected-output values. The missing and
out-of-range checks reject invalid records as intended. No HDL simulator was available
during preparation; therefore no Vivado/XSIM run is claimed. The waveform is conceptual,
not simulator-captured. No physical signoff is claimed.
