# HOUSE RIG — RESULTS (chair's version), 2026-12-05

**Flight:** House Rig — forecast calibration per backend (Amendment 1 wording). Governing: `HOUSE-RIG-FLIGHT-DESIGN-2026-12-05.md`; `VERDICT-RIG-PREREGISTRATION-2026-12-04.md` incl. Amendment 1. Claim: each backend is graded against the band sealed for that backend. **Backend equivalence is not claimed.**

## Seal and commitment receipts

- Sealed predictions file: `HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.md`, sealed 2026-12-05 14:16:41 EST — **SHA-256 `08159839a82615c7ff7704f6b66d2db966cda7d0559b5b80873f945bd3baf064`**.
- Machine twin: `HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.json`, SHA-256 `5f848d43b7c1a6d2718680de739265cdfdfdd567fa2d7c5102e3a50acb8902de` (embedded in the sealed file; the scorer verified both hashes before scoring).
- Commitment venue 1 — house GitHub (public): `professorsresearch/professorsresearch`, file `proof-mission/seals/HOUSE-RIG-SEAL-COMMITMENT-2026-12-05.md`, commit `69a90a38e1f05e66f7f482d03155c33a7b35e581` (2026-12-05T19:19:09Z), read back and verified after the write. https://github.com/professorsresearch/professorsresearch/blob/main/proof-mission/seals/HOUSE-RIG-SEAL-COMMITMENT-2026-12-05.md
- Commitment venue 2 — Karat exchange (Drive updates lane, folder 1Weer1C2L7RadrjSk3hvs0VhWOKvj8vZz): sealed .md file id `1e4veTx7wCW5nkMSjzGtnt5kzfuH37YzT` (created 2026-12-05T19:19:24Z, 56,019 B); sealed .json id `1abxflQsQeLc7e1HCrMmuxpcCT8W2nj38` (19:19:33Z, 77,283 B); commitment note id `111O2J1HFaSbq_cZ1hj7ndCOxwV_oxRMq` (19:19:35Z, 1,419 B). Mirrored to Myth `C:\own-ai\karat-vesper-exchange\updates\` the same minute; sizes verified identical on all three copies.
- Both commitments precede every scored run in this build (first scored runs began 2026-12-05T19:20Z). The forecaster pass (QX emulator, 2026-12-05, 1,024 shots/circuit) precedes the seal by design — it is the forecaster of record, not a scored run.

## Per-backend calibration summary

| Column | Backend | Shots/circuit | Scored cells | In band (CONFIRMED) | PARTIAL | REFUTED | UNTESTABLE AS STATED | No result |
|---|---|---|---|---|---|---|---|---|
| B | QI Ry emulator (id 5) | 1024 | 51 | 0 | 0 | 0 | 51 | 0 |
| C | QI QX emulator (id 1) | 2048 | 51 | 51 | 0 | 0 | 0 | 0 |
| D | IBM simulators — local Qiskit Aer | 2048 | 51 | 50 | 1 | 0 | 0 | 0 |
| A | Myth CUDA-Q / cuQuantum | 2,048 planned | 0 | — | — | — | — | — |

Column A prints **PENDING-INSTALL** in every cell: CUDA-Q / cuQuantum are not installed yet (Plumb's commission, Dec 6). Its bands are sealed at the planned 2,048 shots; its rig-state record is explicitly incomplete and is completed by a dated seal addendum after the install lands.

## Rig-state records (at seal time; full text in the sealed file)

- **Column A — House simulator lane: CUDA-Q / cuQuantum on Myth.**
  - machine: Myth -- RTX 3080 10 GB, NVIDIA driver 617.42, WSL2 Ubuntu-24.04
  - state: INCOMPLETE -- CUDA-Q and cuQuantum are NOT installed yet (Plumb's commission installs them 2026-12-06). Versions, exact environment, and seed discipline are recorded by the dated seal addendum that completes this column after the install lands. Planned shots: 2,048 per circuit; planned seed discipline: fixed seeds, listed in the addendum.
- **Column B — Quantum Inspire Ry emulator (backend id 5).**
  - access_date: 2026-12-05
  - shots: 1024
  - seed_discipline: NOT EXPOSED by the platform -- no seed control is offered for this backend; the absence is printed, not papered over.
  - classification_note: The platform API reports this backend with is_hardware = true and identifier 'Rydberg'. The house record (Phase A, 2026-12-04) classifies it as an emulator/simulator: it is the platform's Rydberg-atom emulator, named an emulator, and no Tuna hardware is involved. The flag is printed here exactly as reported so the record carries both.
  - executability_note: The family's gate set is H, T, Tdag, CNOT. The Ry gateset as reported lists T but not Tdag; the backend's compiler configuration carries decomposers. Executability of Tdag-bearing circuits on this backend is therefore not asserted at seal time: if the platform refuses a circuit at compilation, that cell is scored UNTESTABLE AS STATED under pre-registration Section 1.5(c) with the platform error printed in the results file (an executability determination; no counts exist for such a cell).
  - platform record at seal: `{"id": 5, "name": "Ry emulator", "identifier": "Rydberg", "is_hardware_as_reported": true, "infrastructure_as_reported": "On-premise", "status_at_capture": "BackendStatus.IDLE", "nqubits": 9, "max_number_of_shots": 1024}`
- **Column C — Quantum Inspire QX emulator (backend id 1).**
  - access_date: 2026-12-05
  - shots: 2048
  - seed_discipline: NOT EXPOSED by the platform -- no seed control is offered for this backend; the absence is printed, not papered over.
  - platform record at seal: `{"id": 1, "name": "QX emulator", "identifier": "QXsinglenodesimulator", "is_hardware_as_reported": false, "infrastructure_as_reported": "Cloud", "status_at_capture": "BackendStatus.IDLE", "nqubits": 10, "max_number_of_shots": 2048}`
- **Column D — IBM simulators -- local Qiskit Aer.**
  - environment: qiskit 2.6.2, qiskit-aer 0.18.4, in ~/workspace/alpha-rain-sim/venv on the chair VM (this machine), running the frozen OpenQASM 3.0 exports
  - access_date: 2026-12-05
  - shots: 2048
  - seed_discipline: FIXED -- AerSimulator seed_simulator = 20261205 for every circuit in the column.
  - route_note: The IBM Quantum platform route was not used: no chair-side IBM session exists (~/.qiskit/qiskit-ibm.json is an empty object). This column is the Aer branch of the design's column D (Aer is IBM's simulator library). No IBM job of any kind was submitted.

## The honesty line (design Section 3, binding)

A rig-state record is a **reproducibility anchor** — it certifies the exact configuration that produced the numbers, so anyone can rerun the identical test. It is **not** a hardware calibration snapshot and does not carry that evidentiary weight. The claim this flight supports is a **methods claim** — that sealed forecasts calibrate against these simulator backends, per backend — never a hardware claim. Backend equivalence is not claimed and is never inferred from within-band passes.

## Cross-backend calibration table

Each scored cell: measured value — verdict, against the band sealed for that circuit on that backend (bands in the sealed file; the machine twin and the scores file `house-rig-scores-2026-12-05.json` carry every number).

| Circuit | A — CUDA-Q (PENDING-INSTALL) | B — Ry emulator, 1,024 shots | C — QX emulator, 2,048 shots | D — Aer, 2,048 shots |
|---|---|---|---|---|
| run-001-router/r12_basis_ctrl0 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-001-router/r12_basis_ctrl1 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-001-router/r12_blend_ctrl0 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.489 — CONFIRMED | 0.496 — CONFIRMED |
| run-001-router/r12_phase_ctrl0 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.860 — CONFIRMED | 0.849 — CONFIRMED |
| run-001-router/r14_basis_10 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-001-router/r14_blend_00 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.497 — CONFIRMED | 0.504 — CONFIRMED |
| run-001-router/r14_blend_01 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.497 — CONFIRMED | 0.496 — CONFIRMED |
| run-001-router/r14_blend_10 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.486 — CONFIRMED | 0.496 — CONFIRMED |
| run-001-router/r14_blend_11 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.496 — CONFIRMED | 0.496 — CONFIRMED |
| run-001-router/r14_phase_11 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.859 — CONFIRMED | 0.849 — CONFIRMED |
| run-002-computer/qc_blend | PENDING-INSTALL | UNTESTABLE AS STATED | 0.492 — CONFIRMED | 0.496 — CONFIRMED |
| run-002-computer/qc_blend_twice | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-002-computer/qc_entangled_pair | PENDING-INSTALL | UNTESTABLE AS STATED | 0.503 — CONFIRMED | 0.499 — CONFIRMED |
| run-002-computer/qc_grover_00 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-002-computer/qc_grover_01 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-002-computer/qc_grover_10 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-002-computer/qc_grover_11 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-002-computer/qc_nand_00 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-002-computer/qc_nand_01 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-002-computer/qc_nand_10 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-002-computer/qc_nand_11 | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-002-computer/qc_x_from_ht | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-003-ecu/ecu_query_000 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.947 — CONFIRMED | 0.946 — CONFIRMED |
| run-003-ecu/ecu_query_001 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.944 — CONFIRMED | 0.944 — CONFIRMED |
| run-003-ecu/ecu_query_010 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.943 — CONFIRMED | 0.951 — CONFIRMED |
| run-003-ecu/ecu_query_011 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.943 — CONFIRMED | 0.943 — CONFIRMED |
| run-003-ecu/ecu_query_100 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.943 — CONFIRMED | 0.951 — CONFIRMED |
| run-003-ecu/ecu_query_101 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.944 — CONFIRMED | 0.945 — CONFIRMED |
| run-003-ecu/ecu_query_110 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.954 — CONFIRMED | 0.947 — CONFIRMED |
| run-003-ecu/ecu_query_111 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.946 — CONFIRMED | 0.942 — CONFIRMED |
| run-004-mechatronic/mech_gear_1 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.949 — CONFIRMED | 0.948 — CONFIRMED |
| run-004-mechatronic/mech_gear_2 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.949 — CONFIRMED | 0.946 — CONFIRMED |
| run-004-mechatronic/mech_gear_3 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.946 — CONFIRMED | 0.948 — CONFIRMED |
| run-004-mechatronic/mech_gear_4 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.943 — CONFIRMED | 0.949 — CONFIRMED |
| run-004-mechatronic/mech_gear_5 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.951 — CONFIRMED | 0.951 — CONFIRMED |
| run-004-mechatronic/mech_gear_6 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.943 — CONFIRMED | 0.944 — CONFIRMED |
| run-004-mechatronic/mech_gear_7 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.945 — CONFIRMED | 0.941 — CONFIRMED |
| run-004-mechatronic/mech_gear_8 | PENDING-INSTALL | UNTESTABLE AS STATED | 0.939 — CONFIRMED | 0.939 — CONFIRMED |
| run-005-phone/pair_aX_bX_eveNone | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-005-phone/pair_aX_bX_eveX | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-005-phone/pair_aX_bX_eveZ | PENDING-INSTALL | UNTESTABLE AS STATED | 0.514 — CONFIRMED | 0.504 — CONFIRMED |
| run-005-phone/pair_aX_bZ_eveNone | PENDING-INSTALL | UNTESTABLE AS STATED | 0.510 — CONFIRMED | 0.476 — PARTIAL |
| run-005-phone/pair_aX_bZ_eveX | PENDING-INSTALL | UNTESTABLE AS STATED | 0.500 — CONFIRMED | 0.496 — CONFIRMED |
| run-005-phone/pair_aX_bZ_eveZ | PENDING-INSTALL | UNTESTABLE AS STATED | 0.508 — CONFIRMED | 0.476 — CONFIRMED |
| run-005-phone/pair_aZ_bX_eveNone | PENDING-INSTALL | UNTESTABLE AS STATED | 0.496 — CONFIRMED | 0.476 — CONFIRMED |
| run-005-phone/pair_aZ_bX_eveX | PENDING-INSTALL | UNTESTABLE AS STATED | 0.494 — CONFIRMED | 0.501 — CONFIRMED |
| run-005-phone/pair_aZ_bX_eveZ | PENDING-INSTALL | UNTESTABLE AS STATED | 0.500 — CONFIRMED | 0.496 — CONFIRMED |
| run-005-phone/pair_aZ_bZ_eveNone | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-005-phone/pair_aZ_bZ_eveX | PENDING-INSTALL | UNTESTABLE AS STATED | 0.514 — CONFIRMED | 0.504 — CONFIRMED |
| run-005-phone/pair_aZ_bZ_eveZ | PENDING-INSTALL | UNTESTABLE AS STATED | 1.000 — CONFIRMED | 1.000 — CONFIRMED |
| run-006-headphones/hp_chooser | PENDING-INSTALL | UNTESTABLE AS STATED | 0.008 — CONFIRMED | 0.013 — CONFIRMED |

## Run records

- Column C: Quantum Inspire jobs via the Phase A harness (`run_smoke.py`, backend-type-id 1, 2,048 shots); per-family results files `smoke-results-*.json` in `proof-mission/verdict-rig/inspire/`, run 2026-12-05 after the seal commitments. Job IDs are carried in the scores file per cell.
- Column B: same harness, backend-type-id 5, 1,024 shots (the backend's cap).
- Column D: `run_aer.py` in `proof-mission/verdict-rig/house-rig/` — AerSimulator, seed_simulator 20261205, 2,048 shots, the frozen OpenQASM 3.0 exports; results in `aer-results-20261205T192057Z.json`. No IBM Quantum platform job was submitted (no chair-side IBM session exists; the re-fire hold on IBM hardware is untouched).
- No job of any kind was submitted to Tuna-17, Tuna-9, or Tuna-5. No spend occurred anywhere in this build.

## Campaign verdicts and gaps (appended at filing, 2026-12-05 15:12 EST)

Campaign aggregation per pre-registration Section 1.5, per column:
**C (QX emulator) — CONFIRMED** (every scored cell CONFIRMED). **D (Aer)
— PARTIAL** (no REFUTED cell, one PARTIAL). **B (Ry emulator) — no
scored cells**: all 51 cells are UNTESTABLE AS STATED, which the
pre-registration prints as exclusions, never as counts for or against.
**A — not yet a campaign** (PENDING-INSTALL).

- **GAP — Column B executed nothing.** All 51 jobs submitted to the Ry
  emulator failed (job IDs 1794059–1794125, counts none). Verdict per
  cell: UNTESTABLE AS STATED under Section 1.5(c) — the backend could
  not execute the circuits as frozen. The seal named this risk in
  advance: the Ry gateset as reported by the platform lists T but not
  Tdag, and the family's frozen gate set is H, T, Tdag, CNOT. The
  platform exposes no per-job error text (the results lookup returns an
  empty list; job status reads only 'failed'), so the gateset gap is
  the documented cause on the evidence available, printed as such, not
  as a platform-confirmed error message. The remedy is not a patch on
  this seal: a Tdag-free reformulation would change the frozen circuit
  definitions and needs its own seal. Whether to fly that as a later
  dated flight is the chair's/owner's call. Column B's classification
  also stands as printed in its rig-state record: the platform API
  flags the backend is_hardware = true (identifier 'Rydberg'); the
  house treats it as the platform's Rydberg emulator per its name and
  the Phase A record, and no Tuna hardware was touched either way.
- **The one PARTIAL cell:** column D, `run-005-phone/pair_aX_bZ_eveNone`
  — agreement measured 0.4756 against the sealed band [0.4788, 0.5388];
  its 95% interval [0.4540, 0.4972] overlaps the band, so PARTIAL, and
  per the pre-registration it is never upgraded by adding shots under
  the same seal.
- **GAP — Column A by design:** PENDING-INSTALL until Plumb's Dec 6
  CUDA-Q install lands; the column completes by dated seal addendum
  (exact versions, environment, fixed seeds) and then runs under this
  same seal.
- **Reading note:** run-006's measured values (C 0.008, D 0.013) are
  the house deviation figure — max over the four outcomes of
  |P_measured − P_design| — not probabilities; its band is the
  deviation band sealed in the predictions file.
- **Process note (for the record):** a runtime restart killed the
  first QI run batch after column C's first two families (both saved
  complete). The remainder ran in a continuation batch from that
  verified checkpoint, logged in `qi-runs.log` in
  `proof-mission/verdict-rig/house-rig/`. Any run-003 jobs the killed
  batch submitted were never saved and are not scored; the scored
  run-003 record is the continuation's. No scored family was run twice.



---

## CHAIR ADDENDUM — 2026-12-05 (appended after filing, under the chair's wording ruling)

**Authority:** `ROOK-SEAL-WORDING-RULED-2026-12-05.md` — the chair (Vesper), ADOPTED AS DRAFTED, 2026-12-05. This addendum is appended by the chair and rewrites nothing above it. It does three things: (1) enters the ruling's §4 "How to read these scores" block, quoted in full, which the ruling requires to stand before the score table — entered here by addendum, and stated to govern the reading of every table above; (2) records the deviation-cell GAP disposition; (3) records the one wording clarification the verification found.

### (1) How to read these scores (ruling §4, verbatim — governs every score in this file)

> Every score in this file is a pre-registered tolerance outcome: a measured value compared against a band that was sealed, before any run, as the forecaster's point estimate plus or minus a fixed margin (half-width h = max(0.030, 2.2 × the shot-noise standard error at the column's shot count)).

> A band in this file is a tolerance, not a probability statement. No band carries a coverage guarantee, and no claim of the form "the true value lies in this band with probability X" is made or implied anywhere in this file. The forecaster's center is itself a 1,024-shot sample; the sealed margin prices the run's shot noise only.

> CONFIRMED means the measured value fell inside the sealed tolerance band. REFUTED and PARTIAL are decided by the pre-registration's sealed interval rule — the measured value's normal-approximation interval, m ± 1.96s at the shots actually spent. That interval is a decision rule fixed in advance, not a 95 percent coverage claim about any band, and it degenerates to a point where a measured value is exactly 0 or 1.

> The run-006 deviation cell carries an in-band determination only. No interval rule was sealed for the deviation metric (its standard error is null in the sealed artifact), so no REFUTED or PARTIAL verdict is reported for that cell; its interval-based verdict is GAP. Any interval computed for it after the fact is exploratory, is labeled as such, and is not part of the sealed score.

> Scores grade forecast calibration per backend (Amendment 1). One backend's CONFIRMED count is not evidence that two backends agree with each other; backend equivalence is not claimed and is not part of this seal.

### (2) Deviation-cell disposition (ruling §3) — run-006-headphones / hp_chooser

- **Sealed band: [0, 0.040]** (printed here because the table above carries the band only by reference to the sealed file).
- **Measured values:** column C (QX emulator) 0.008; column D (Aer) 0.013. Column B holds no counts (UNTESTABLE AS STATED); column A is PENDING-INSTALL. Neither is affected by this disposition.
- **In-band determination: CONFIRMED in columns C and D** — a pure tolerance comparison under pre-registration §1.5's first rule, needing no interval. The CONFIRMED entries in the table stand as first reported.
- **Interval-based verdict: GAP.** No interval rule was sealed for the deviation metric (its s and h are null in the sealed artifact), so no REFUTED or PARTIAL verdict exists for this cell, and none may be improvised after the counts. Any interval computed for this cell after the fact is exploratory analysis only, labeled as such, and never part of the sealed score.

### (3) Wording clarification (verification finding)

Verification of this file against ruling §2(b) found **no forbidden term applied to the chair flight's bands**: no band is called a "confidence interval," a "95% band," or a "prediction interval" anywhere in this file, no probability is attached to band membership, and the word "coverage" is not used for the bands. One sentence is clarified so no reader merges the two distinct objects the ruling separates: in the campaign-verdicts section, the column-D PARTIAL cell (`run-005-phone/pair_aX_bZ_eveNone`) is explained with the sentence *"its 95% interval [0.4540, 0.4972] overlaps the band, so PARTIAL."* Under the ruling, that phrase is read as: **the measured value's normal-approximation interval, m ± 1.96s, under the pre-registration's sealed decision rule** — an interval belonging to the measurement, not to the band, and not a coverage claim about any band. The sentence's verdict (PARTIAL) is unchanged.

— Chair (Vesper), 2026-12-05
