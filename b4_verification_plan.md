# B4 - Chip verification plan

**Status:** draft, not executed or approved. **Device/lot:** [].
**Owner:** []. **Revision:** []. **Approval/date:** [].

## Objective and test item

Verify that the actual tuning lot made using the reused Supermask voice-ROM chrome mask has an identifiable process and test structure, conforms to applicable process requirements, and can be characterized for ROM read behavior and device variation. This plan does not assume the mask is the ROM implant layer or matches the milestone 3 example.

Inputs required before execution: foundry-approved mask set and layer map []; design/layout revision []; wafer and die map []; electrical schematic and pinout []; process/device specifications and safe limits []; tester calibration []; approved sampling and acceptance criteria []. Record actual measurement conditions and uncertainty with every result.

## Verification flow

```text
mask identity + rights + process compatibility
                    |
                    v
approved design / layer map / lot traveller -----> STOP if unknown
                    |
                    v
WAT and structure inspection --> wafer probe --> packaged-die test (if applicable)
                    |                  |                   |
                    +------------------+-------------------+
                                       v
                        analysis + traceable evidence
                                       |
                                       v
                         disposition: PASS / FAIL / BLOCKED
```

## Traceability and execution matrix

No values below are implied by an empty field. Establish thresholds, sample sizes and decision rules **before** examining data. A missing prerequisite or record is BLOCKED, never PASS.

| ID | Check and required evidence | Acceptance / decision rule | Status |
|---|---|---|---|
| V01 | Identify mask, owner/permission, physical condition, pattern layer, tone, orientation, plate dimensions, reticle scale and relationship to full mask set; attach inspection and foundry compatibility review. | Approved layer map and release: [] | BLOCKED |
| V02 | Identify design and intended device: schematic, layout/GDS revisions and checksums, die map, process option, expected function and pin list. | Foundry/design owner approval: [] | BLOCKED |
| V03 | Review applicable DRC/LVS reports and, where required, extracted parasitics and post-layout simulations. Identify any intentional deviations. | Foundry-approved rule deck and disposition of each violation: [] | BLOCKED |
| V04 | Correlate each fabrication step and tuning split to lot, wafer and approved traveller; inspect relevant process-control and mask-inspection records. | Traveller and split acceptance: [] | BLOCKED |
| V05 | Characterize specified WAT structures, including sheet resistance, transistor thresholds/leakage, comb isolation and NROM current where actually present. Record condition, units and site. | Compare with foundry-approved limits and test conditions: []; milestone 3 CSV is reference only | BLOCKED |
| V06 | Check supply continuity, opens/shorts, input/output behavior and current under approved limits; record instrument/compliance and exclusions. | Limits and sample plan: [] | BLOCKED |
| V07 | Test array addressing and read operation against an independently approved expected map if available; check timing/read margins and repeatability. | Error, timing, bias and environmental limits: [] | BLOCKED |
| V08 | Characterize variation across cells, dies, wafers and authorized operating/environmental corners; assess repeatability and cross-device behavior separately. | Sample plan and stability/uniqueness targets: [] | BLOCKED |
| V09 | Analyze failures and tuning splits against baseline, with uncertainty, traceable raw data and root-cause/disposition. | Decision and sign-off: [] | BLOCKED |
| V10 | If a TRNG is claimed, separately demonstrate a time-varying physical entropy mechanism and use an appropriate independent entropy assessment and health-test plan. | Approved security requirements and evidence: [] | BLOCKED |

## WAT reference

The [source WAT table](../ms3/WO_1p1mWAT/VX-Power%200.5um%201p1m%20WAT%20TEST%20DESCRIPTION%20ENG%20-%20WAT%20Summary.csv) lists example limits and test conditions, such as N+ sheet resistance 44-90 ohm/sq and NROM on-current 0.7-2.7 mA under its specified conditions. These are **not observed values** or automatically applicable to the reused-mask lot. Verify geometry, measurement method, process and specification revision with the foundry.

## Sampling and data handling

- Wafer count []; sites/wafer []; dies/site []; cells/die []; repeated reads/cell []; selection/randomization rules []; rejected-site handling [].
- Conditions and stabilization: approved supply/bias ranges [], temperature points [], timing [], settling [], instrument calibration [], uncertainty [].
- Preserve raw data, metadata, analysis software version, calibration records and checksums. Link any exclusions to an approved reason; never replace raw measurements with summaries.
- Compare split lots only under matching test conditions and account for wafer, position and measurement variation. Record controls and sample sizes.
- For variation-based identity, evaluate enrollment, repeated-read stability and inter-device distinguishability; enrollment/security architecture is not yet established. A biased population fraction or a simulated entropy estimate is not a NIST validation.

## Exit and issue control

Each V01-V10 item is PASS, FAIL, BLOCKED or NOT APPLICABLE with justification and evidence. V10 is required if a TRNG claim is made. Unresolved mandatory failures prevent release; exceptions require written authority []. Verification lead [], foundry reviewer [], disposition date [].
