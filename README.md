# WO milestone 4: verification, measurement and fabrication

Period in the task plan: 1 June to 30 November 2026.

## Status and deliverables

| Item | Deliverable | Status |
|---|---|---|
| B4 | [Chip verification plan](b4_verification_plan.md) | Draft; chip design, criteria and evidence needed |
| B5 | [Test and measurement platform](b5_test_platform.md), [Python program](test_platform.py), [software tests](test_test_platform.py) | Offline simulation and data analysis only; no hardware driver or validated instrument setup |
| B6 | [Fabrication and tuning report](b6_fabrication_report.md) | User reports fabrication was performed; independent records and results not supplied |

`[]` marks information to be supplied. It is not a zero, a pass or evidence of completion. Do not sign the reports or claim verification, fabrication yield or a completed milestone until the corresponding evidence is attached and reviewed.

## Starting evidence and boundaries

- [Task plan](../WO%20All%20Task%20Plan.md) specifies B4-B6.
- The [milestone 3 report](../ms3/a_report%20WO%20ISP_168_24.pdf) and [B1](../ms3/WO_1p1mWAT/WO_b1.md), [B2](../ms3/WO_1p1mWAT/WO_b2.md), [B3](../ms3/WO_1p1mWAT/WO_b3.md) notes describe a proposed 1T ROM using dopant variation. The example netlists and 3x3 layout are not a signed-off full chip. The 8x8 example uses 0.18 um length and different bit-cell widths; it is not established as a 0.5 um foundry design.
- [WAT specifications](../ms3/WO_1p1mWAT/WO_b1.csv) are limits, not measurements. Their applicability to the actual fabricated lot requires confirmation.
- [Mask photograph](chrome-mask.jpg) shows a Supermask chrome-mask label. The user identifies the mask as a reused voice-ROM mask, model `CS50003A-EM-2AP`. Its layer, polarity, pattern, process compatibility and relationship to [BEL006.gds](../ms2/WO%20ms2%20material/BEL006.gds) remain unverified.
- The user reports that fabrication took place but asked to leave fabrication details as `[]`. No foundry traveller, wafer results or test measurements were provided.

A fixed manufacturing-time dopant variation may be usable as a device fingerprint or PUF; it does not by itself establish fresh random bits on repeated reads. Neither this package nor the example data demonstrates a TRNG, PQC security, NIST compliance, or process suitability.

## Run the offline platform

From this directory, with Python 3.9 or later:

```powershell
python test_platform.py simulate --output example_simulated.csv --seed 42
python test_platform.py analyze --input example_simulated.csv --output example_summary.json
python -m unittest -v test_test_platform
```

The simulator uses deliberately invented values, is not a semiconductor model, and does not connect to instruments. Each output file is created only if it does not already exist. See [platform documentation](b5_test_platform.md) for the schema, interpretation and limitations. Do not present synthetic data as wafer data.

Before any real measurement, an authorized engineer must establish the actual chip pinout, power limits, isolation, instrument current compliance, interlocks and approved procedures. No equipment-control commands or operating voltages are authorized by this package.
