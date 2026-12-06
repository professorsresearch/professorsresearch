# HOUSE RIG — SEALED PREDICTIONS (chair's version)

**Sealed:** 2026-12-05 14:16:41 EST (2026-12-05T19:16:41.844449+00:00 UTC), before any run in this build. The SHA-256 of this file is the seal hash, committed dually per the owner's ruling of 2026-12-05: a dated public file on the house GitHub (professorsresearch/professorsresearch) and a timestamped filing in the Karat exchange. Commitment receipts are printed in the flight's results file.

**Governing documents:** `HOUSE-RIG-FLIGHT-DESIGN-2026-12-05.md`; `VERDICT-RIG-PREREGISTRATION-2026-12-04.md` including Amendment 1.

**Claim under test (Amendment 1 wording):** forecast calibration per backend — each backend is graded against the band sealed for that backend. **Backend equivalence is not claimed and is not part of this seal.**

**Forecaster of record (field 6, every cell):** QI QX-emulator full pass, 2026-12-05, 1,024 shots per circuit (full-pass-results-20261205T050514Z.json), plus the pre-registration band rule. Classical cost: house hardware, $0.

**Band rule:** center p = QX estimate; s_N = sqrt(p(1-p)/N) at the column's shot count N; half-width h = max(0.030, 2.2*s_N); band = [p-h, p+h] clamped to [0, 1]. Run-006 deviation band: [0, max(0.040, dev_QX + 0.025)], identical across columns by construction.

**Shot counts per column (field 5):** A — 2,048 planned (PENDING-INSTALL) · B — 1,024 (the Ry emulator's live cap; floor recomputed below) · C — 2,048 · D — 2,048.

**Shot-noise floor recomputation (part of this sealed record):** s is maximal at p = 0.5 — column A: N = 2048, s_max = 0.01105, 2s_max = 0.02210 · column B: N = 1024, s_max = 0.01562, 2s_max = 0.03125 · column C: N = 2048, s_max = 0.01105, 2s_max = 0.02210 · column D: N = 2048, s_max = 0.01105, 2s_max = 0.02210. Pre-registration Section 1.5(b): a cell is UNTESTABLE on precision grounds if s cannot be made smaller than half the sealed band's width (= h). Here h >= 2.2*s_N > s_N in every cell of every column, so no cell is UNTESTABLE on precision grounds.

**Verdict mapping (field 7, every cell):** CONFIRMED if the measured value falls inside the band; REFUTED if its entire 95 percent interval (m +/- 1.96s at the shots actually spent) lies outside the band; PARTIAL if it falls outside but the interval overlaps the band; UNTESTABLE AS STATED only as declared in the prediction file itself, per pre-registration Section 1.5.

**Machine twin:** `HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.json`, SHA-256 `5f848d43b7c1a6d2718680de739265cdfdfdd567fa2d7c5102e3a50acb8902de` — generated from the same data in the same pass; the scorer verifies this hash before scoring.

## Rig-state records (field 2 anchors, captured at seal time)

A rig-state record is a **reproducibility anchor**: it certifies the exact configuration that produced the numbers, so anyone can rerun the identical test. It is **not** a hardware calibration snapshot and does not carry that evidentiary weight. The claim this flight supports is a methods claim — that sealed forecasts calibrate against these simulator backends, per backend — never a hardware claim.

### Column A — House simulator lane: CUDA-Q / cuQuantum on Myth

- machine: Myth -- RTX 3080 10 GB, NVIDIA driver 617.42, WSL2 Ubuntu-24.04
- state: INCOMPLETE -- CUDA-Q and cuQuantum are NOT installed yet (Plumb's commission installs them 2026-12-06). Versions, exact environment, and seed discipline are recorded by the dated seal addendum that completes this column after the install lands. Planned shots: 2,048 per circuit; planned seed discipline: fixed seeds, listed in the addendum.

### Column B — Quantum Inspire Ry emulator (backend id 5)

- platform record at seal: `{"id": 5, "name": "Ry emulator", "identifier": "Rydberg", "is_hardware_as_reported": true, "infrastructure_as_reported": "On-premise", "status_at_capture": "BackendStatus.IDLE", "nqubits": 9, "default_number_of_shots": 1024, "max_number_of_shots": 1024}`
- access_date: 2026-12-05
- shots: 1024
- seed_discipline: NOT EXPOSED by the platform -- no seed control is offered for this backend; the absence is printed, not papered over.
- classification_note: The platform API reports this backend with is_hardware = true and identifier 'Rydberg'. The house record (Phase A, 2026-12-04) classifies it as an emulator/simulator: it is the platform's Rydberg-atom emulator, named an emulator, and no Tuna hardware is involved. The flag is printed here exactly as reported so the record carries both.
- executability_note: The family's gate set is H, T, Tdag, CNOT. The Ry gateset as reported lists T but not Tdag; the backend's compiler configuration carries decomposers. Executability of Tdag-bearing circuits on this backend is therefore not asserted at seal time: if the platform refuses a circuit at compilation, that cell is scored UNTESTABLE AS STATED under pre-registration Section 1.5(c) with the platform error printed in the results file (an executability determination; no counts exist for such a cell).

### Column C — Quantum Inspire QX emulator (backend id 1)

- platform record at seal: `{"id": 1, "name": "QX emulator", "identifier": "QXsinglenodesimulator", "is_hardware_as_reported": false, "infrastructure_as_reported": "Cloud", "status_at_capture": "BackendStatus.IDLE", "nqubits": 10, "default_number_of_shots": 1024, "max_number_of_shots": 2048}`
- access_date: 2026-12-05
- shots: 2048
- seed_discipline: NOT EXPOSED by the platform -- no seed control is offered for this backend; the absence is printed, not papered over.

### Column D — IBM simulators -- local Qiskit Aer

- environment: qiskit 2.6.2, qiskit-aer 0.18.4, in ~/workspace/alpha-rain-sim/venv on the chair VM (this machine), running the frozen OpenQASM 3.0 exports
- access_date: 2026-12-05
- shots: 2048
- seed_discipline: FIXED -- AerSimulator seed_simulator = 20261205 for every circuit in the column.
- route_note: The IBM Quantum platform route was not used: no chair-side IBM session exists (~/.qiskit/qiskit-ibm.json is an empty object). This column is the Aer branch of the design's column D (Aer is IBM's simulator library). No IBM job of any kind was submitted.

## Cells

Fields 1, 3, 6, 7 are shared per circuit and printed once; fields 2, 4, 5 are per column. Field 6 is the forecaster of record (header); field 7 is the verdict mapping (header).

### run-001-router/r12_basis_ctrl0

1. **Circuit:** r12_basis_ctrl0 — SHA-256 of the frozen cQASM definition: `70788d354709f5ee184b3571003bbb39731796c47b684d2acbbb44fea5f936cc`; of the source OpenQASM 3.0 export: `fe043b5d5603b76e0dd3d9673fd5f9de8b1b3ffa6477421d8db9a6562e08e8a6`.
3. **Metric:** Success probability: P(outcome 0010), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-001-router/r12_basis_ctrl1

1. **Circuit:** r12_basis_ctrl1 — SHA-256 of the frozen cQASM definition: `9a0d4b05a0c226db93265f94385a814fca87f64f30428df2a4f28351a6fa1ecf`; of the source OpenQASM 3.0 export: `fed3a30fbe1814f7d890fbfd1627211efc9a6c1f34676f2c86ce96aa167532a9`.
3. **Metric:** Success probability: P(outcome 1001), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-001-router/r12_blend_ctrl0

1. **Circuit:** r12_blend_ctrl0 — SHA-256 of the frozen cQASM definition: `a42caa05c33422580bf8f2822c192441f6ea8b8f4b4e75c539b9b87100391656`; of the source OpenQASM 3.0 export: `40c0ddee75ac75f37ecdfcb79eee2580100bd1c1d2dddcc22282a9a39bf5de48`.
3. **Metric:** Success probability: P(outcome 0010), the design-dominant outcome (stored IBM Aer reference, P 0.500; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.479, 0.539] | 0.509 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.474, 0.543] | 0.509 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.479, 0.539] | 0.509 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.479, 0.539] | 0.509 | 0.0111 | 0.030 | 2048 | SEALED |

### run-001-router/r12_phase_ctrl0

1. **Circuit:** r12_phase_ctrl0 — SHA-256 of the frozen cQASM definition: `54595d053cfaff34badeb2ab0f6c4735db99511aaec04a7deedf8e2e88f64a61`; of the source OpenQASM 3.0 export: `81bc798be705963ab2e0a80cd6c39dfce9cc79f89f5fe40ba9df76487dfaf7a0`.
3. **Metric:** Success probability: P(outcome 0000), the design-dominant outcome (stored IBM Aer reference, P 0.853; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.817, 0.877] | 0.847 | 0.0080 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.817, 0.877] | 0.847 | 0.0113 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.817, 0.877] | 0.847 | 0.0080 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.817, 0.877] | 0.847 | 0.0080 | 0.030 | 2048 | SEALED |

### run-001-router/r14_basis_10

1. **Circuit:** r14_basis_10 — SHA-256 of the frozen cQASM definition: `165b7a602a69efdd71a23b790e1000202256497629e4243c0324b0c873c631d7`; of the source OpenQASM 3.0 export: `6663e7950546c4fbc7a83301bf84da4886dd55797c9cd2b87707f39e85a1adbf`.
3. **Metric:** Success probability: P(outcome 1000010), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-001-router/r14_blend_00

1. **Circuit:** r14_blend_00 — SHA-256 of the frozen cQASM definition: `d118dfad70e2fd9758a78f5c58274582d388c4fa7f4953ed00a57a7e5f9614cc`; of the source OpenQASM 3.0 export: `cdcae19653b4cd74d24c5409b47d1dc0fd8991ab1683de8d0a58d847ac8ba68f`.
3. **Metric:** Success probability: P(outcome 0000000), the design-dominant outcome (stored IBM Aer reference, P 0.504; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.489, 0.549] | 0.519 | 0.0110 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.484, 0.553] | 0.519 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.489, 0.549] | 0.519 | 0.0110 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.489, 0.549] | 0.519 | 0.0110 | 0.030 | 2048 | SEALED |

### run-001-router/r14_blend_01

1. **Circuit:** r14_blend_01 — SHA-256 of the frozen cQASM definition: `ccf0e7a70c058f51ea09f2c64e31cde9d2dba0bc1b9e127616fc3b5d9979139c`; of the source OpenQASM 3.0 export: `ca63d250ed7ed01fd92d36e638af8e63f866e78fe88f646d92d2579009f94196`.
3. **Metric:** Success probability: P(outcome 0100100), the design-dominant outcome (stored IBM Aer reference, P 0.508; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.468, 0.528] | 0.498 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.464, 0.532] | 0.498 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.468, 0.528] | 0.498 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.468, 0.528] | 0.498 | 0.0111 | 0.030 | 2048 | SEALED |

### run-001-router/r14_blend_10

1. **Circuit:** r14_blend_10 — SHA-256 of the frozen cQASM definition: `1a4089039a9801aaa948c69719656b05e5078c1e364e587b0631db5dbc295b04`; of the source OpenQASM 3.0 export: `13e83673881d5128112945bb2e090e1d40250d98cde26cd970b81ded5dbd0abe`.
3. **Metric:** Success probability: P(outcome 1000010), the design-dominant outcome (stored IBM Aer reference, P 0.502; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.484, 0.544] | 0.514 | 0.0110 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.479, 0.548] | 0.514 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.484, 0.544] | 0.514 | 0.0110 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.484, 0.544] | 0.514 | 0.0110 | 0.030 | 2048 | SEALED |

### run-001-router/r14_blend_11

1. **Circuit:** r14_blend_11 — SHA-256 of the frozen cQASM definition: `9684c5ac3806c2cbbbf68ce79e78dbcb8ee3f9f1a404b8dcde0dd5aef32748ab`; of the source OpenQASM 3.0 export: `217f5c19504999b9219f26c12b7191b9c0d97c232d72dc537c54090759481689`.
3. **Metric:** Success probability: P(outcome 1100001), the design-dominant outcome (stored IBM Aer reference, P 0.510; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.482, 0.542] | 0.512 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.477, 0.546] | 0.512 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.482, 0.542] | 0.512 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.482, 0.542] | 0.512 | 0.0111 | 0.030 | 2048 | SEALED |

### run-001-router/r14_phase_11

1. **Circuit:** r14_phase_11 — SHA-256 of the frozen cQASM definition: `30553632316819e252a29e4b7243463018f5d63a20aca48280d8754c0a9532a2`; of the source OpenQASM 3.0 export: `7a2edf1706c060513c1c111bc55e4e94bc6dfdebb459fe8c2262a9ea9c129db3`.
3. **Metric:** Success probability: P(outcome 1100000), the design-dominant outcome (stored IBM Aer reference, P 0.847; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.826, 0.886] | 0.856 | 0.0077 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.826, 0.886] | 0.856 | 0.0110 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.826, 0.886] | 0.856 | 0.0077 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.826, 0.886] | 0.856 | 0.0077 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_blend

1. **Circuit:** qc_blend — SHA-256 of the frozen cQASM definition: `5946278ab7aa66e797b6a7984d202bd21b38d4f7dfb9d50cd82e84a0fbe18bdc`; of the source OpenQASM 3.0 export: `dd3c9a0f5ca76638791446e5eaea7dd2ebe950aa662d7cc57e7402acb0a5f8aa`.
3. **Metric:** Success probability: P(outcome 1), the design-dominant outcome (stored IBM Aer reference, P 0.513; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.451, 0.511] | 0.481 | 0.0110 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.447, 0.516] | 0.481 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.451, 0.511] | 0.481 | 0.0110 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.451, 0.511] | 0.481 | 0.0110 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_blend_twice

1. **Circuit:** qc_blend_twice — SHA-256 of the frozen cQASM definition: `9e25b39a0565ba536d280d3e17200284dec7582b9e0d2108c6465daf51a4b1f3`; of the source OpenQASM 3.0 export: `999c924775bb7fe41ebf7a0d48d076c8573ecb6123c5bf5aca0edf11c3624e01`.
3. **Metric:** Success probability: P(outcome 0), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_entangled_pair

1. **Circuit:** qc_entangled_pair — SHA-256 of the frozen cQASM definition: `5251402c24b63a9b5a2839c8c1d55bf4188015488f9b942de8005908ef36ff7d`; of the source OpenQASM 3.0 export: `9bb22cb4e9dfee89afa77e87040341a539ffe9935cb5945e1882ccfa56af22af`.
3. **Metric:** Success probability: P(outcome 00), the design-dominant outcome (stored IBM Aer reference, P 0.527; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.484, 0.544] | 0.514 | 0.0110 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.479, 0.548] | 0.514 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.484, 0.544] | 0.514 | 0.0110 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.484, 0.544] | 0.514 | 0.0110 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_grover_00

1. **Circuit:** qc_grover_00 — SHA-256 of the frozen cQASM definition: `f517cba73641def37e8a227ab3029cb716f097aaa53a2904ff87e5770bca491e`; of the source OpenQASM 3.0 export: `274f239e5bce12e44c971616d1a2212f8489ae2b6c2685aafccd2b1365a0b596`.
3. **Metric:** Success probability: P(outcome 00), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_grover_01

1. **Circuit:** qc_grover_01 — SHA-256 of the frozen cQASM definition: `3ebd76bbe346b10299d6b16b876c7bdf857ddcfb83ceaf102eaf5c47d50a451e`; of the source OpenQASM 3.0 export: `609b2a3ac6de3c6f7129ce6296eb820001be69df6b22c0a8cc6a72497696096d`.
3. **Metric:** Success probability: P(outcome 01), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_grover_10

1. **Circuit:** qc_grover_10 — SHA-256 of the frozen cQASM definition: `ceabd9657af0debdc9fd7286f2781b28238762d12b3a610ce476df17767c7d47`; of the source OpenQASM 3.0 export: `f4d157a9e7b4beda6e1d73a805a4725fc6038e0de34a767ac801f57d0fccf0c3`.
3. **Metric:** Success probability: P(outcome 10), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_grover_11

1. **Circuit:** qc_grover_11 — SHA-256 of the frozen cQASM definition: `1575e3e827d7f04084f4b6a5c2b51f864451f248524d065c2dc5b28c5023fb39`; of the source OpenQASM 3.0 export: `8f52dd134408ec3327e09cbb918b7793c6fc245c3079d6c10d08febebfadc29c`.
3. **Metric:** Success probability: P(outcome 11), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_nand_00

1. **Circuit:** qc_nand_00 — SHA-256 of the frozen cQASM definition: `742f0c9cf92550880dd772466abad088acd9f4541999efe579526b5a3de69c6d`; of the source OpenQASM 3.0 export: `2f6c2505d10168dcc6710d4802dac12ec2b23b6c0400d6f8d02d798dbefb0587`.
3. **Metric:** Success probability: P(outcome 001), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_nand_01

1. **Circuit:** qc_nand_01 — SHA-256 of the frozen cQASM definition: `99587f2684c3af0324e850a3486efee43e29bc1f37a04d1a811df74711cec7e6`; of the source OpenQASM 3.0 export: `054d6f76bf346c7bf50e2896c0eefd2e4b8c3f9acfc560645cc0045229a37e6d`.
3. **Metric:** Success probability: P(outcome 011), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_nand_10

1. **Circuit:** qc_nand_10 — SHA-256 of the frozen cQASM definition: `e8c1d76449fc1805f35c713f6d75eb5826e573335cb9e62de700454e1b43a926`; of the source OpenQASM 3.0 export: `b59db6577ffb55ddf66f339ded52189d276295c4239ede3e8a8df52ceef1bfe1`.
3. **Metric:** Success probability: P(outcome 101), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_nand_11

1. **Circuit:** qc_nand_11 — SHA-256 of the frozen cQASM definition: `7c57142010af96b9e43e14c158e97733a092f25999f3520d4b7137bb3eeb29ef`; of the source OpenQASM 3.0 export: `19b00d107b847a42a0f67b45eda2680554cd3ec8cbf509e75764fff954b4b046`.
3. **Metric:** Success probability: P(outcome 110), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-002-computer/qc_x_from_ht

1. **Circuit:** qc_x_from_ht — SHA-256 of the frozen cQASM definition: `b0fc3eb9e68f0292a83a7afe78f9301ae0b8d8e1f23bfc7ddd2c4cd0403d83bb`; of the source OpenQASM 3.0 export: `1f0350f90860d3d4e937c272546da058f0bd2999e08eb67939f7d7b58fcfaad7`.
3. **Metric:** Success probability: P(outcome 1), the design-dominant outcome (stored IBM Aer reference, P 1.000; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-003-ecu/ecu_query_000

1. **Circuit:** ecu_query_000 — SHA-256 of the frozen cQASM definition: `eeb5170598977c6dba417c80531cf5c89a021a1e527f2a7bb3627889a558ec8f`; of the source OpenQASM 3.0 export: `be09c3ac3183b9325584f9258774c14799078886f8a7c47753ef1511883ae6f0`.
3. **Metric:** Success probability: P(outcome 000), the design-dominant outcome (stored IBM Aer reference, P 0.936; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.922, 0.982] | 0.952 | 0.0047 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.922, 0.982] | 0.952 | 0.0067 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.922, 0.982] | 0.952 | 0.0047 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.922, 0.982] | 0.952 | 0.0047 | 0.030 | 2048 | SEALED |

### run-003-ecu/ecu_query_001

1. **Circuit:** ecu_query_001 — SHA-256 of the frozen cQASM definition: `0d09592d6924e28ff28e475ad57ca2c8e22a853a4961b806eecc871875bc0f4e`; of the source OpenQASM 3.0 export: `88463a25a8a7ec8ad726aa5304b41604638ac2af0238f7f014b0ce372e1a4d9c`.
3. **Metric:** Success probability: P(outcome 001), the design-dominant outcome (stored IBM Aer reference, P 0.941; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.911, 0.971] | 0.941 | 0.0052 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.911, 0.971] | 0.941 | 0.0073 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.911, 0.971] | 0.941 | 0.0052 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.911, 0.971] | 0.941 | 0.0052 | 0.030 | 2048 | SEALED |

### run-003-ecu/ecu_query_010

1. **Circuit:** ecu_query_010 — SHA-256 of the frozen cQASM definition: `a56175ebe91852628660a46ef5eeb7d40a5a9b64d3ab4c75d98607071511f2d0`; of the source OpenQASM 3.0 export: `bbcddef57fc960b37e36507ba3ebcde5bd6d70530f85a5d92e7dd5906019a10a`.
3. **Metric:** Success probability: P(outcome 010), the design-dominant outcome (stored IBM Aer reference, P 0.950; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.908, 0.969] | 0.939 | 0.0053 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.908, 0.969] | 0.939 | 0.0075 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.908, 0.969] | 0.939 | 0.0053 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.908, 0.969] | 0.939 | 0.0053 | 0.030 | 2048 | SEALED |

### run-003-ecu/ecu_query_011

1. **Circuit:** ecu_query_011 — SHA-256 of the frozen cQASM definition: `eebb75539d1b5ac297fd5c67aaa6b542ee0962febaa81f028e680b58a60a0bed`; of the source OpenQASM 3.0 export: `e7c3b5637c527646d657bdea4f062e609daea118cb4351b4ebaa35b2020139b4`.
3. **Metric:** Success probability: P(outcome 011), the design-dominant outcome (stored IBM Aer reference, P 0.938; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.901, 0.961] | 0.931 | 0.0056 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.901, 0.961] | 0.931 | 0.0079 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.901, 0.961] | 0.931 | 0.0056 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.901, 0.961] | 0.931 | 0.0056 | 0.030 | 2048 | SEALED |

### run-003-ecu/ecu_query_100

1. **Circuit:** ecu_query_100 — SHA-256 of the frozen cQASM definition: `1a57b5a4e02ca04fe05f2c0383810699da375aa5f157f07bda41fa663c9e81f9`; of the source OpenQASM 3.0 export: `a46437b8726aeefa0ad5ca3ae55342a6fff59ea5dd9e59239576a65b0f717fb3`.
3. **Metric:** Success probability: P(outcome 100), the design-dominant outcome (stored IBM Aer reference, P 0.958; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.930, 0.990] | 0.960 | 0.0043 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.930, 0.990] | 0.960 | 0.0061 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.930, 0.990] | 0.960 | 0.0043 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.930, 0.990] | 0.960 | 0.0043 | 0.030 | 2048 | SEALED |

### run-003-ecu/ecu_query_101

1. **Circuit:** ecu_query_101 — SHA-256 of the frozen cQASM definition: `9c421d7412022b54d2df8a2d5b7a41326d87ad969b9b9f9a361973422cb0422f`; of the source OpenQASM 3.0 export: `806da8538db2b671ef00e4a06b30420c22992e5198505c4e3839a6a6ba55662c`.
3. **Metric:** Success probability: P(outcome 101), the design-dominant outcome (stored IBM Aer reference, P 0.951; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.917, 0.977] | 0.947 | 0.0049 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.917, 0.977] | 0.947 | 0.0070 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.917, 0.977] | 0.947 | 0.0049 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.917, 0.977] | 0.947 | 0.0049 | 0.030 | 2048 | SEALED |

### run-003-ecu/ecu_query_110

1. **Circuit:** ecu_query_110 — SHA-256 of the frozen cQASM definition: `b3632f8763ad8698c7fafeb019a966eda6ca5d964c6ccd6ff76734ba54c6b609`; of the source OpenQASM 3.0 export: `a727b3945057997c28a92d4e12e5a18d15e8cb89157581dcd72e9274478368a5`.
3. **Metric:** Success probability: P(outcome 110), the design-dominant outcome (stored IBM Aer reference, P 0.932; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.918, 0.978] | 0.948 | 0.0049 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.918, 0.978] | 0.948 | 0.0069 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.918, 0.978] | 0.948 | 0.0049 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.918, 0.978] | 0.948 | 0.0049 | 0.030 | 2048 | SEALED |

### run-003-ecu/ecu_query_111

1. **Circuit:** ecu_query_111 — SHA-256 of the frozen cQASM definition: `d4ade93ef5a4fc167e106bd7bf714ebacc18e8a246d1a4e829b12758b01dfee0`; of the source OpenQASM 3.0 export: `c4eca790f6d98d4436349e55e5a018760b13ae3f175a9127a1131e66c70c17a2`.
3. **Metric:** Success probability: P(outcome 111), the design-dominant outcome (stored IBM Aer reference, P 0.948; house key convention).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.923, 0.983] | 0.953 | 0.0047 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.923, 0.983] | 0.953 | 0.0066 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.923, 0.983] | 0.953 | 0.0047 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.923, 0.983] | 0.953 | 0.0047 | 0.030 | 2048 | SEALED |

### run-004-mechatronic/mech_gear_1

1. **Circuit:** mech_gear_1 — SHA-256 of the frozen cQASM definition: `95cd9ee7ca274307b54eb699011a255e97a31122a64023c6ca3c00d5cad64a56`; of the source OpenQASM 3.0 export: `4e20563e89bfaa1db953e516877e4915ca7336f7e7ce3d5089bc53670279fe18`.
3. **Metric:** P(find): total probability of the marked-index cells (00000, 00001 in house key convention; design P(find) 0.9453, stored-Aer marked mass 0.944).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.909, 0.970] | 0.940 | 0.0053 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.909, 0.970] | 0.940 | 0.0075 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.909, 0.970] | 0.940 | 0.0053 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.909, 0.970] | 0.940 | 0.0053 | 0.030 | 2048 | SEALED |

### run-004-mechatronic/mech_gear_2

1. **Circuit:** mech_gear_2 — SHA-256 of the frozen cQASM definition: `80c337549db087813de3807043e11ca712ecf38ee156a589218947ccc6e02c5c`; of the source OpenQASM 3.0 export: `b7d38e7ae5112e931921dbb707f780c36c07283ae40a3647e41007a28dd45ef6`.
3. **Metric:** P(find): total probability of the marked-index cells (10000, 10001 in house key convention; design P(find) 0.9453, stored-Aer marked mass 0.940).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.915, 0.975] | 0.945 | 0.0050 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.915, 0.975] | 0.945 | 0.0071 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.915, 0.975] | 0.945 | 0.0050 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.915, 0.975] | 0.945 | 0.0050 | 0.030 | 2048 | SEALED |

### run-004-mechatronic/mech_gear_3

1. **Circuit:** mech_gear_3 — SHA-256 of the frozen cQASM definition: `1d17388f0cda0f0f6fd73f363c8988810848e4a875a3b7f471a632a25ff71f65`; of the source OpenQASM 3.0 export: `c5698ff76224ad83b84006f77c13933e30877e353ba8c6a4f3d49a1c6a68c01c`.
3. **Metric:** P(find): total probability of the marked-index cells (01000, 01001 in house key convention; design P(find) 0.9453, stored-Aer marked mass 0.938).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.919, 0.979] | 0.949 | 0.0049 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.919, 0.979] | 0.949 | 0.0069 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.919, 0.979] | 0.949 | 0.0049 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.919, 0.979] | 0.949 | 0.0049 | 0.030 | 2048 | SEALED |

### run-004-mechatronic/mech_gear_4

1. **Circuit:** mech_gear_4 — SHA-256 of the frozen cQASM definition: `cb7cbabccd95661704df2f630247b9c79e80fb0f42b121a6edcac42368afb405`; of the source OpenQASM 3.0 export: `23e3d7748d5075cb19d38ed880756dc860e48a5836179acffd6c371ab9575f6f`.
3. **Metric:** P(find): total probability of the marked-index cells (11000, 11001 in house key convention; design P(find) 0.9453, stored-Aer marked mass 0.947).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.915, 0.975] | 0.945 | 0.0050 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.915, 0.975] | 0.945 | 0.0071 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.915, 0.975] | 0.945 | 0.0050 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.915, 0.975] | 0.945 | 0.0050 | 0.030 | 2048 | SEALED |

### run-004-mechatronic/mech_gear_5

1. **Circuit:** mech_gear_5 — SHA-256 of the frozen cQASM definition: `7ad462a67297b864638ce665cbc460161a38674a376faffa00e6504d013c7392`; of the source OpenQASM 3.0 export: `d9a419456b9446bbbcec1acc33c8e014f4e57227b2bb0f48f719701082f19fc4`.
3. **Metric:** P(find): total probability of the marked-index cells (00100, 00101 in house key convention; design P(find) 0.9453, stored-Aer marked mass 0.959).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.916, 0.976] | 0.946 | 0.0050 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.916, 0.976] | 0.946 | 0.0070 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.916, 0.976] | 0.946 | 0.0050 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.916, 0.976] | 0.946 | 0.0050 | 0.030 | 2048 | SEALED |

### run-004-mechatronic/mech_gear_6

1. **Circuit:** mech_gear_6 — SHA-256 of the frozen cQASM definition: `af0d40dda7c704bc1c5661056e77d375bdb6325b83cb5b9b904010f8c66ddea0`; of the source OpenQASM 3.0 export: `d14e5803132712164df1d320a3377bfcb78635593980031694d7f933ac09b512`.
3. **Metric:** P(find): total probability of the marked-index cells (10100, 10101 in house key convention; design P(find) 0.9453, stored-Aer marked mass 0.945).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.902, 0.962] | 0.932 | 0.0056 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.902, 0.962] | 0.932 | 0.0079 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.902, 0.962] | 0.932 | 0.0056 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.902, 0.962] | 0.932 | 0.0056 | 0.030 | 2048 | SEALED |

### run-004-mechatronic/mech_gear_7

1. **Circuit:** mech_gear_7 — SHA-256 of the frozen cQASM definition: `b3f5b83f8e1b36eac0fec9f26c8fddce8c9b133bac5021c098e14224837fa3d8`; of the source OpenQASM 3.0 export: `feaa15405d958c9ed249e1b6c8ce6d0ebb2bd947fc129715a6c1d62266c2a42d`.
3. **Metric:** P(find): total probability of the marked-index cells (01100, 01101 in house key convention; design P(find) 0.9453, stored-Aer marked mass 0.957).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.925, 0.985] | 0.955 | 0.0046 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.925, 0.985] | 0.955 | 0.0065 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.925, 0.985] | 0.955 | 0.0046 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.925, 0.985] | 0.955 | 0.0046 | 0.030 | 2048 | SEALED |

### run-004-mechatronic/mech_gear_8

1. **Circuit:** mech_gear_8 — SHA-256 of the frozen cQASM definition: `8c654ab073d40496f57bba008155819dda7c7f17e72343f5cca773140b0b25de`; of the source OpenQASM 3.0 export: `f29d386e2c1c5c4ba91d91a988ddb0daf2bde3c93d607cf15a963777c1ae5cf4`.
3. **Metric:** P(find): total probability of the marked-index cells (11100, 11101 in house key convention; design P(find) 0.9453, stored-Aer marked mass 0.951).

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.918, 0.978] | 0.948 | 0.0049 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.918, 0.978] | 0.948 | 0.0069 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.918, 0.978] | 0.948 | 0.0049 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.918, 0.978] | 0.948 | 0.0049 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aX_bX_eveNone

1. **Circuit:** pair_aX_bX_eveNone — SHA-256 of the frozen cQASM definition: `d20b64c302b4969f1744f176285d222a3b7f056c1f63da4a2aedfde0e5c4a8d7`; of the source OpenQASM 3.0 export: `4fbd82912b1736053111bce25c6c24479ab05519f4515e12d2a8d89ca245cf1c`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aX_bX_eveX

1. **Circuit:** pair_aX_bX_eveX — SHA-256 of the frozen cQASM definition: `25c76997cb0c841c30e1b31ae60e22175cbaa73e9a053eafa1bfb5935b89fa5f`; of the source OpenQASM 3.0 export: `84f223080eff6f632fc5ee6a3382f313447f59f3aee9731a333f80c5341e01e2`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aX_bX_eveZ

1. **Circuit:** pair_aX_bX_eveZ — SHA-256 of the frozen cQASM definition: `f0b074bfabdd925a4d80e30ba10e0d4fb62b3360b2ee6ea01c3da2b084796111`; of the source OpenQASM 3.0 export: `84a497d5d067d3236405ddfa18c3bd2c3a164c451832365f3ac0789f3ee4ef6b`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.469, 0.529] | 0.499 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.465, 0.533] | 0.499 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.469, 0.529] | 0.499 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.469, 0.529] | 0.499 | 0.0111 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aX_bZ_eveNone

1. **Circuit:** pair_aX_bZ_eveNone — SHA-256 of the frozen cQASM definition: `7b1b8561d5c745e331377a0b02290ab17ab98560efae8cdd0b02aaebae371d5b`; of the source OpenQASM 3.0 export: `bf0f1519b734151953ea348bd4cfc33c78155d90f51447e222b30f00e6310279`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.479, 0.539] | 0.509 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.474, 0.543] | 0.509 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.479, 0.539] | 0.509 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.479, 0.539] | 0.509 | 0.0111 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aX_bZ_eveX

1. **Circuit:** pair_aX_bZ_eveX — SHA-256 of the frozen cQASM definition: `4217c1f9611c0e87fa69ed108d9b9789d403e5646b61ed504b55d39924e2b954`; of the source OpenQASM 3.0 export: `a369adceb62d5bec7169936f1f887c5e4d3b589e7b9373feaec4e7206d4079f2`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.478, 0.538] | 0.508 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.473, 0.542] | 0.508 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.478, 0.538] | 0.508 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.478, 0.538] | 0.508 | 0.0111 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aX_bZ_eveZ

1. **Circuit:** pair_aX_bZ_eveZ — SHA-256 of the frozen cQASM definition: `e41e4c6e51de4ae6bd4cd577061eb4fe51448857f498ee066fdb101db8e3b9d9`; of the source OpenQASM 3.0 export: `5ddc753b7796a95fde795bfab6c5df126171150f9bc7063e635f66dbc0798d8e`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.473, 0.533] | 0.503 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.469, 0.537] | 0.503 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.473, 0.533] | 0.503 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.473, 0.533] | 0.503 | 0.0111 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aZ_bX_eveNone

1. **Circuit:** pair_aZ_bX_eveNone — SHA-256 of the frozen cQASM definition: `16e90a1cfc0d4cbd67a802064cbba1cfb792083b792cf4ad9271b65e409272f8`; of the source OpenQASM 3.0 export: `8b745dada8acbdbc8ab8b59820069abf357d2688fad32c8b7b11f7c751745b22`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.463, 0.523] | 0.493 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.459, 0.527] | 0.493 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.463, 0.523] | 0.493 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.463, 0.523] | 0.493 | 0.0111 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aZ_bX_eveX

1. **Circuit:** pair_aZ_bX_eveX — SHA-256 of the frozen cQASM definition: `6de23679a14938b5ac600b41f2be03170cc3160dc4fcc6a157aafa54acdb920c`; of the source OpenQASM 3.0 export: `197fc2e4d3b17e255fd73d3eeb515e23f534da1f3f94af4112155b832424ca5e`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.473, 0.533] | 0.503 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.469, 0.537] | 0.503 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.473, 0.533] | 0.503 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.473, 0.533] | 0.503 | 0.0111 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aZ_bX_eveZ

1. **Circuit:** pair_aZ_bX_eveZ — SHA-256 of the frozen cQASM definition: `d6d310ad65598d85f13a05b1b75dd4b7abc6ebd7b5c808410cc92d96f65a3988`; of the source OpenQASM 3.0 export: `f7d25c96e0d73cd7b36993c220dfb3f7bfc073df965c6d4426f8cccd2c4db8eb`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.482, 0.542] | 0.512 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.477, 0.546] | 0.512 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.482, 0.542] | 0.512 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.482, 0.542] | 0.512 | 0.0111 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aZ_bZ_eveNone

1. **Circuit:** pair_aZ_bZ_eveNone — SHA-256 of the frozen cQASM definition: `b37f1d3680e2c0e146402bee296829cc6cc1fdb836a11bb092d45318289fab3c`; of the source OpenQASM 3.0 export: `6134c12e29fb717af2e6c71ab37b0d5b8afd92e6dc642819b2509c41fceaa24d`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aZ_bZ_eveX

1. **Circuit:** pair_aZ_bZ_eveX — SHA-256 of the frozen cQASM definition: `e65c74a6e7a80ae9db8e8f3923193efe7a2f37941bb339f76d402cacd3fc534e`; of the source OpenQASM 3.0 export: `30d2ad10553ba6aa27436aa234aab030a9d0423b02f2d3c8ff6c905b6fe23b53`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.482, 0.542] | 0.512 | 0.0111 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.477, 0.546] | 0.512 | 0.0156 | 0.034 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.482, 0.542] | 0.512 | 0.0111 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.482, 0.542] | 0.512 | 0.0111 | 0.030 | 2048 | SEALED |

### run-005-phone/pair_aZ_bZ_eveZ

1. **Circuit:** pair_aZ_bZ_eveZ — SHA-256 of the frozen cQASM definition: `6f7188a72bcb9c8c0c77aa0549a0b613324cba89a5528aa8505e5cff8082fc19`; of the source OpenQASM 3.0 export: `0438e82bb1f6a4a1218837536f139c3222d6779e3cfdcbe9b998f9d5624e1903`.
3. **Metric:** Agreement probability P(Alice == Bob) for this pair circuit, in (Bob, Alice) key space.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.970, 1.000] | 1.000 | 0.0000 | 0.030 | 2048 | SEALED |

### run-006-headphones/hp_chooser

1. **Circuit:** hp_chooser — SHA-256 of the frozen cQASM definition: `f039a86627c2c91b7772052405ed302b65914fa577ded64acbbcc479a65f661a`; of the source OpenQASM 3.0 export: `d1f202941b72d9f1fb097fa3670d3d7a712748f1a9f75479ed650e96d153792a`.
3. **Metric:** Deviation figure: max over the four outcomes of |P_measured - P_design| against the graded Aer design probabilities; the house bar is 0.025.

| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |
|---|---|---|---|---|---|---|---|
| A | Myth CUDA-Q / cuQuantum (house lane) | [0.000, 0.040] | dev_QX 0.013 | — | — | 2048 | PENDING-INSTALL |
| B | Quantum Inspire Ry emulator (backend id 5) | [0.000, 0.040] | dev_QX 0.013 | — | — | 1024 | SEALED |
| C | Quantum Inspire QX emulator (backend id 1) | [0.000, 0.040] | dev_QX 0.013 | — | — | 2048 | SEALED |
| D | IBM simulators -- local Qiskit Aer | [0.000, 0.040] | dev_QX 0.013 | — | — | 2048 | SEALED |

Cells sealed: 51 circuits × 4 columns (column A PENDING-INSTALL in every cell).
