# B5 - Chip test and measurement platform

**Status:** conceptual hardware architecture; executable **offline simulator and CSV analyzer** only. Hardware, chip pinout, interface, ratings and acceptance thresholds remain []. No real device has been controlled or measured by this package.

## Platform drawing

```text
                   ENGINEERING WORKSTATION
        +--------------------------------------------+
        | approved procedure, raw-data store,        |
        | analysis software, version + provenance    |
        +-------------------+------------------------+
                            | instrument interface [] (future)
               +------------+----------------+
               |                             |
        +------v--------------+       +------v----------------+
        | SMU / supply []     |       | digital pattern /     |
        | compliance,        |       | capture / timing []    |
        | interlocks []      |       | voltage levels []      |
        +------+-------------+       +------+----------------+
               |                            |
               +-------------+--------------+
                             |
                      +------v-------+
                      | fixture /    |  pin map, isolation,
                      | probe card []|  protective network []
                      +------+-------+
                             |
                    +--------v---------+
                    | wafer/die DUT [] |
                    +------------------+
```

The drawing describes possible test functions, not a wiring schematic, validated instrument configuration or authorization to energize a device. A single instrument may implement several functions. An engineer must approve safety interlocks, power sequencing and all limits for actual hardware.

## Proposed connection drawing

```text
Function                Fixture assignment               DUT designation
-------------------     --------------------------       ---------------
Supply / return    ---> approved supply and return  ---> [] / []
Address / control  ---> level-compatible I/O        ---> []
Digital readout    <--- capture instrument          <--- []
Analog monitor     <--- high-impedance/SMU input    <--- []
Chuck / temperature <-> qualified thermal station   <-> []
```

This is a functional mapping, **not an identified pinout**. Verify actual pins, body/substrate connection, probe contact, drive levels, maximum ratings, reference polarity, grounding, ESD controls and isolation from the foundry-approved device documentation. Do not connect based on the examples in milestone 3.

## Acquisition and analysis flow

1. Review V01-V06 in the [verification plan](b4_verification_plan.md), including limits and instrument calibration. Resolve blockers before testing.
2. Record lot, wafer, die/site, device revision, instrument IDs, calibration, operator, date, limits and settings in a controlled laboratory record. The example CSV does not capture all of this metadata.
3. Use an approved procedure to collect repeated bit reads at approved test points; separately collect process WAT data with its original conditions and units.
4. Import appropriately formatted measurements into the offline analyzer. Keep the original file and provenance; do not relabel simulated data as measured.
5. Review the per-sample, per-bias statistics and attach raw data, scripts and interpretations to V07-V09. Assess PUF/TRNG claims separately.

Hardware specification: instrument models [], interface [], fixture revision [], die/pin map [], limits [], equipment-control software [], operator []. Design and implementation of an actual instrument driver, fixture and interlocks are **not included**.

## Offline program

[test_platform.py](test_platform.py) provides:

- `simulate`: deterministic **synthetic** repeated-read observations from a toy threshold/noise model. Biases and distributions are illustrative only, not process parameters or safe operating recommendations.
- `analyze`: strict CSV input validation and descriptive statistics, grouped by origin, run, sample and bias. It does not communicate with instruments and makes no pass/fail decision.

Example from this directory:

```powershell
python test_platform.py simulate --output example_simulated.csv --seed 42 --samples 2 --cells 16 --reads 4
python test_platform.py analyze --input example_simulated.csv --output example_summary.json
python -m unittest -v test_test_platform
```

Output paths must not already exist. Data is explicitly labeled `simulated`; generated output is reproducible for a given seed and arguments.

### Input CSV contract

Header, in any order: `origin,run_id,sample_id,cell_id,bias_v,read_index,bit`.

| Field | Meaning |
|---|---|
| `origin` | Exactly `simulated` or `measured`; for measured data this is a user-supplied declaration, not independently authenticated. |
| `run_id`, `sample_id`, `cell_id` | Nonempty identifiers without surrounding whitespace. Sample identity should resolve to a laboratory wafer/die record. |
| `bias_v` | Finite decimal bias in volts; meaning and actual approved limits must be recorded externally. |
| `read_index` | Nonnegative integer indexing a read within a cell and bias. |
| `bit` | `0` or `1`. |

Rows must be unique by origin, run, sample, cell, bias and read index. Separate conditions such as temperature or timing into separate runs; this schema does not record them. A run must not mix simulated and measured origins. Preserve full conditions separately. An empty file, malformed data or duplicate measurement is an error.

### Output interpretation

For each group, the analyzer reports cell/observation counts, the fraction of cells whose **first recorded read** was one, and `-log2(max(p, 1-p))` as a descriptive marginal-bias statistic. It compares each later read with that cell's first recorded read and reports the mismatch count and proportion. No repeats means the mismatch proportion is `null`, not zero.

The bias statistic is **not** an estimate of conditional or temporal entropy, a PUF security evaluation, a NIST SP 800-90B assessment, or proof of a TRNG. Correlation, sample selection, process drift, environmental stability, confidence intervals and inter-die comparisons require separate study. No compliance or yield result is produced.

## B5 acceptance and handover

Simulation-software checks: automated tests pass []; reviewer/date []; software revision []. Hardware platform: schematic and BOM []; safe operating envelope []; fixture validation []; calibration []; measured end-to-end demonstration []; acceptance []. These are separate gates; a software pass does not complete the hardware platform.
