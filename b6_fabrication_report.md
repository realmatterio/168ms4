# B6 - Test-chip fabrication and process-tuning report

**Record status:** the user reports that fabrication was performed. No fabrication records were supplied for independent verification. Every `[]` must be completed from actual dated records; this is a report template, not proof of fabrication, yield, successful tuning or milestone completion.

Report author []; organization []; report revision []; date completed []; reviewer/approval [].

## Objective and mask identification

Evaluate whether a reused voice-ROM chrome mask can participate in a compatible test-chip process and support the measurements in [B4](b4_verification_plan.md). The [label photograph](chrome-mask.jpg) identifies a Supermask chrome mask; the user identifies it as `CS50003A-EM-2AP`. The image alone does not establish what is patterned, chip functionality, process compatibility, or whether the mask was used in a wafer run.

| Field | Evidence-based entry |
|---|---|
| Mask maker | Shenzhen Supermask / 清溢光電, as identified on label |
| Mask type / model | Chrome mask / CS50003A-EM-2AP, as supplied by user |
| Mask lot and label date | See photograph; record independently verified values: [] |
| Mask owner and reuse authorization | [] |
| Original voice-ROM design and intended mask layer | [] |
| Layer polarity/tone, dimensions, scale and orientation | [] |
| Inspection, contamination, damage and qualification | [] |
| Relationship to BEL006 and milestone 3 design | [] |
| Foundry/process compatibility decision and approval | [] |
| Remaining mask set, design files and revisions | [] |

Do not assume that one reused plate constitutes a complete mask set, that it matches a 0.5 um process, or that its features implement a randomized ROM.

## Fabrication and tuning flow

```text
documented reuse rights + mask identification
       -> mask inspection and foundry compatibility review
       -> approved design, mask set, baseline and split plan
       -> foundry-controlled wafer processing and traveller
       -> process-control/WAT and inspection
       -> probe and/or package test
       -> compare baseline and tuning splits
       -> approve next experiment or document disposition
```

This is a documentation flow, not a process recipe. Record actual steps, parameter values and tolerances only from the authorized foundry traveller. Any change to masks or process requires foundry review and change control.

## Actual lot record

| Field | Actual value or reference |
|---|---|
| Foundry / site / process and revision | [] |
| Order, traveller, lot and wafer identifiers | [] |
| Start, completion and release dates | [] |
| Fabricated design, die revision and mask-set identification | [] |
| Reused mask layer and operation; evidence of use | [] |
| Other layers/masks and their source | [] |
| Wafer count, wafer IDs, wafer size and materials | [] |
| Authorized process changes and deviations | [] |
| Process-control records, inspection and WAT results | [] |
| Wafer map, photographs, probe records and files | [] |
| Packaging details if any | [] |
| Final foundry disposition and signed evidence | [] |

## Tuning experiment record

Do not fill in a split or result without an actual source record. A controlled comparison requires a baseline, one or more documented changes, consistent test conditions and identifiable samples.

| Split ID | Wafer/die IDs | Baseline or approved change | Control record / actual settings | Measurement reference | Result / uncertainty | Disposition |
|---|---|---|---|---|---|---|
| [] | [] | [] | [] | [] | [] | [] |
| [] | [] | [] | [] | [] | [] | [] |

Hypothesis []; controlled variables []; sampling plan []; confounders []; acceptance criteria approved before analysis []; comparison and statistical method []; deviations []; conclusions supported by results []; limitations []; next action [].

## Results and delivery

Actual devices produced []; electrical results []; failed/excluded devices and reasons []; yield definition and denominator []; calculated yield []; open issues []; evidence links []. None is established by the synthetic B5 program.

**Fabrication conclusion:** user-reported fabrication; pending source records and reviewer verification.

**Release decision:** BLOCKED pending traceable fabrication records, verified mask/process compatibility and applicable B4 test results. Prepared by [] on []; reviewed by [] on []; approved by [] on [].
