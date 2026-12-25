# SWYNEX VLSI Design Internship — Task 04
## Document Timing and Results

This repository contains a reproducible, synthetic practice-case analysis for Task 04.

### What is included
- `data/practice-data-original.csv` — unchanged supplied 16-row input.
- `data/data-dictionary-original.csv` — unchanged supplied field dictionary.
- `data/validation-template-original.csv` — unchanged supplied validation template.
- `data/practice-results.csv` — reference-model outputs for all 16 supplied rows.
- `data/validation-results.csv` — three validation scenarios.
- `rtl/digital_controller.v` — reconstructed combinational RTL baseline.
- `rtl/tb_digital_controller.v` — HDL testbench for the 16 supplied vectors.
- `scripts/validate.py` — Python reference-model and input-integrity checks.
- `reports/simulation-report.md` — assumptions, timing discussion, results and limitations.
- `evidence/validation-log.txt` — actual Python check log.
- `evidence/conceptual-waveform.png` — illustrative waveform, not a simulator capture.

### Reconstructed logic
The supplied table has one asserted output (T08). The consistent rule inferred from all
16 rows is:

`output = (~reset) & enable & input_a & input_b`

`reset` is treated as active-high inhibit because all rows with `reset=1` have output 0.
This is an inference from the supplied practice data, not a separately supplied design spec.

### Run the Python checks
Requires Python 3 and pandas:
```bash
python scripts/validate.py
```

### Run the HDL testbench
Open the project in Xilinx Vivado, add `rtl/digital_controller.v` and
`rtl/tb_digital_controller.v`, set `tb_digital_controller` as simulation top, and run
Behavioral Simulation. The HDL simulation has not been run in the authoring environment.

### Important limitations
- All supplied data is fictional/synthetic.
- The source CSV has no clock, clock period, propagation delay, or reset sequencing fields.
- Therefore this baseline is combinational; no clocked timing or physical timing signoff is claimed.
- The waveform image is conceptual and illustrative, not a captured Vivado waveform.
- Missing and out-of-range cases are input-integrity tests, not valid binary RTL vectors.
