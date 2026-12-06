# VERDICT RIG PRE-REGISTRATION: The Proof Mission's First Quantum Campaign

**Status: RULED BY THE OWNER, 2026-12-04 ~22:48 EST (voice call).** Chris adopted the large-lab pattern: hold the pilot until the method is clean, and carry the honest-outcome name so nothing gets overclaimed. The rulings: (1) **The 3a pilot is NOT adopted.** Flight 3 flies whole, after the RCCX batch rework, exactly as chartered; the standing gate (no IBM hardware spend until the free error-pattern analysis and the decisive RCCX batch land, PR-1 to PR-11) stands unamended. (2) **The cap question is moot** (nothing flies early, so no cap is set; any future pilot proposal returns for its own cap ruling). (3) **Verdict naming: UNTESTABLE AS STATED is adopted** into the sealed verdict set beside CONFIRMED, REFUTED, and PARTIAL, as defined in Section 1.5; UNCHECKABLE-BY-ANYONE remains C-1's distinct term in Section 2 and the two are never merged. The protocol sections below stand as the pre-registration of record; Section 3 is retained as the written record of the proposal and its ruling.
**Filed:** 2026-12-04, America/New_York. **Custody:** Vesper chairs, Karat co-chairs (audit and tracking), per the Proof Mission charter.
**Sources of record:** the Quantum Round Cross-Examination (pass 2 merged ruling, Review lane, 2026-12-04) · Horizon Works QUANTUM-NEXT-CONCEPTS-2026-12-04 (C-1) · the Proof Mission Charter (2026-12-04) · the graded HL Synthesis (Rounds 54 to 56, draft for the chair) · the Quantum Leverage Map (2026-12-04) · the house IBM run record (Runs 001 to 006, Alpha Rain filings, 2026-12-03).
**Budget rule:** every number in this document traces to one of those sources or prints as TO BE SET BY OWNER. A provenance table closes the document.

---

## 1. THE STRAWMAN HUNT PROTOCOL

The Strawman Hunt is the Proof Mission's first quantum campaign (cross-examination ruling: pass 1's vendor-claim reproduction, reclassified as a campaign of the flagship, not a new program; ranked first on the merged list). Its instrument is the Verdict Rig: one frozen circuit family, run identically on every reachable backend, one verdict per circuit per backend, published either way. Espada's doctrine binds the campaign: both sides honest, meaning the classical reference gets its best fighter and the data-encoding and loading costs count in the quantum budget wherever a comparison is drawn.

### 1.1 The claim under test

> **For every circuit in the frozen family, the result is a property of the circuit, not of the backend: each backend's measured success probability (or, where the circuit's metric is a deviation, its measured fidelity figure) falls inside the band sealed for that circuit and that backend before the run.**

This is the platforms' own implicit claim, stated so it can fail: a circuit result quoted from one backend is treated by the field as the circuit's result. If a backend lands outside its sealed band, the claim is refuted for that cell, and the campaign publishes the refutation with the same prominence as a confirmation. A confirmation is a successful flight. A refutation is a successful flight. (Charter, "What counts as a proof.")

### 1.2 The frozen family and the reference set

The family is the house's six Alpha Rain circuits, frozen by hash before any new run (circuit definitions, transpilation settings, and metric definitions fixed in the prediction file, Section 1.3). The IBM Heron r2 results already in hand are the reference set; they are evidence, not a fresh spend.

| Circuit | Subject | Reference status on IBM Heron r2 (record, 2026-12-03) |
|---|---|---|
| Run 001 | Router | Run on ibm_fez; NOT verified (5 PASS, 4 DEGRADED, 1 FAIL) |
| Run 002 | Small computer design | Kingston re-run 12 of 12 PASS, HARDWARE-VERIFIED |
| Run 003 | ECU | FAILED on ibm_marrakesh and on the ibm_kingston re-fire (0 of 8 both times; correct argmax in all cases; cause graded circuit depth) |
| Run 004 | Transmission | FAILED on ibm_marrakesh and on the ibm_kingston re-fire (0 of 8 both times; same depth diagnosis) |
| Run 005 | Phone key exchange | HARDWARE-VERIFIED (agreement 643 of 643; Eve QBER 0.2669 against a 0.25 design figure) |
| Run 006 | Headphones (audio) | HARDWARE-VERIFIED (worst deviation 0.0152 inside the 0.025 bar) |

Reference backends used to date: ibm_fez, ibm_kingston, ibm_marrakesh, all 156-qubit Heron r2, reached through the IBM Quantum Open Plan. House trust bound from this record: simulator predictions are trustworthy to about depth 12, and that figure is an upper bound, not a floor.

Two cautions ride on the reference set, printed here so no later verdict inherits them silently:

- Runs 003 and 004 enter the campaign as REFUTED-shaped cells on IBM already (the depth diagnosis), not as open questions. The campaign's new information on those circuits is whether a second backend family reproduces the failure at the same depth, which is what discriminates a depth law from a backend habit.
- The no-backfill rule (Section 3.3) applies to the reference set too: a past run supports a sealed-prediction comparison only where its calibration snapshot was saved at fire time. Cells without a fire-time snapshot are reference context, not scored cells.

### 1.3 Backends

- **IBM Heron r2 (reference set, in hand).** No new IBM spend is authorized by this draft. Any re-fire sits behind the standing gates (Section 3.4) and a campaign RU cap TO BE SET BY OWNER out of the remaining 4.266729 RU (IBM's counter, 2026-12-04: 5.733271 RU consumed of the 10 RU monthly Open Plan allowance).
- **Quantum Inspire, Tuna-17 (second backend, access held, never run).** Account live since 2026-12-02; no circuit has ever run on it. This is the campaign's first genuinely new data: the identical frozen family on a second provider's hardware. Live cap: 2,048 shots per job (the live account governs; the research catalogue's figure above 100,000 shots per job is wrong, and the record has already corrected itself on this point). Publication terms for Quantum Inspire are UNVERIFIED on the record; a terms read is owed before any published verdict names the backend.
- **Trapped-ion (named gap, not a backend in this campaign).** The Heron-versus-ion head-to-head is saturated as a novelty claim (Linke et al., PNAS 2017, ran the same circuits on superconducting and ion hardware; QED-C and SupermarQ occupy the benchmark ground), and no seat found a $0 trapped-ion route (the Open Quantum free-credit allocation is UNSOURCED). The campaign therefore prints the ion column as an empty column, labeled GAP, in every published table. An empty labeled column is a finding about access, not a silent omission.

### 1.4 The sealed-prediction format

One prediction file per campaign batch, sealed before the first run of that batch. Each cell (one circuit on one backend) carries:

1. Circuit identifier and the SHA-256 hash of its frozen definition.
2. Backend name, and the calibration snapshot identifier or timestamp for that backend at seal time.
3. The metric, defined in one line (success probability, or the circuit's deviation figure, with its bar where the house record already carries one, as in Run 006's 0.025).
4. The predicted band: a lower and upper bound for the metric, stated as numbers.
5. The planned shot count for the cell.
6. The forecaster: who or what produced the band (a named method, for example Aer noise model, ESP, or a stated naive rule), so the campaign scores forecasters as well as backends.
7. The verdict the cell would return for each possible outcome region, by the rules in Section 1.5, so no verdict is improvised after the counts arrive.

**Sealing discipline.** The prediction file is hashed (SHA-256) and the hash is committed to a public, append-only location the house cannot quietly edit after the fact, before the first run of the batch. The file itself is published in full with the campaign artifact (Section 4). The commitment venue is an open design decision on the record (Horizon C-6 names it unsolved); the chair fixes the venue before the first seal, and this document does not pretend it is already fixed. A prediction whose timestamp does not precede the run it judges is not a prediction; it is excluded and the exclusion is printed.

### 1.5 Verdict rules, defined by numbers

Notation per cell: the sealed band is [lo, hi]; the measured value is m from n shots; for a success-probability metric the shot-noise standard error is s = sqrt(m(1-m)/n), and the 95 percent interval is m plus or minus 1.96s. For a deviation metric, s is the standard error of the deviation estimate at n shots, computed the same way from the counts.

- **CONFIRMED:** m falls inside [lo, hi].
- **REFUTED:** the entire 95 percent interval lies outside [lo, hi], on either side. The measurement excludes the sealed band at the sealed precision.
- **PARTIAL:** m falls outside [lo, hi] but the 95 percent interval overlaps the band. The run happened, the counts are real, and at the shot count actually spent the measurement cannot separate a hit from a miss. PARTIAL is a statement about precision, not a softened REFUTED, and it is never upgraded after the fact by adding shots to the same cell under the same seal (added shots are a new batch, a new seal).
- **UNTESTABLE AS STATED:** declared in the prediction file itself, before any run, when any of these holds for the cell: (a) the claim's terms cannot be operationalized for that circuit on that backend (no metric definition survives contact with the backend's actual output); (b) the achievable shot budget cannot make s smaller than half the sealed band's width, so no outcome could separate CONFIRMED from REFUTED at the band's own precision (on Tuna-17 at the 2,048-shot cap, s cannot go below about 0.011 for a probability near 0.5, which floors the useful band width at about 0.022); (c) the backend cannot execute the circuit as frozen (width, depth, or connectivity), so running it would test a different circuit than the one sealed. A cell declared UNTESTABLE AS STATED is reported in the published table with its cause. It is never declared after results are seen.

**Campaign verdict.** The claim in Section 1.1 is universal, so the campaign verdict aggregates as follows: REFUTED if at least one scored cell is REFUTED; CONFIRMED if every scored cell is CONFIRMED; PARTIAL if no cell is REFUTED and at least one scored cell is PARTIAL. UNTESTABLE cells are exclusions with causes, printed beside the verdict, never counted for or against it.

### 1.6 Budgets

- **IBM:** $0 new spend under this draft. Reference set in hand. Any additional IBM run requires the owner's ruling and a campaign cap TO BE SET BY OWNER, drawn against the remaining 4.266729 RU, behind the gates in Section 3.4.
- **Quantum Inspire (Tuna-17):** at most 2,048 shots per job (platform cap, live account). Jobs per circuit TO BE SET BY OWNER; the record carries no figure, and this draft invents none.
- **Classical reference cost:** simulator and analysis work runs on house hardware at $0. Where a cell's band comes from a classical forecast, the forecast's compute cost is recorded in the cell, per the both-sides-honest doctrine.
- **Total campaign cost:** $0 in money. The scarce currencies are IBM RU (gated, mostly unspent by this campaign) and owner attention at the ruling points.

---

## 2. THE C-1 TENSOR-NETWORK AUDIT PROTOCOL (the verification horizon, far field)

The verification-horizon program is one program at two ranges (cross-examination ruling). The near field is the noise atlas: simulator-versus-hardware divergence where hardware runs exist, at house scale, bounded by the depth-12 trust bound. The far field is Horizon C-1: tensor-network contraction at HPC scale, independently recomputing what a QPU should have produced on circuits far past the local trust bound, published as a map of where QPU output is independently checkable at all, and where checkability itself runs out.

### 2.1 What the audit certifies, and what it cannot

**It certifies** agreement, per circuit family and backend, between the QPU's published or measured output and the best classical contraction the stated budget can buy, with the contraction budget (method, bond-dimension ladder, agreement metric) printed beside every figure. Where the bond ladder converges (the agreement figure stops moving as bond dimension rises) and the QPU agrees inside the sealed tolerance, the cell is CONFIRMED: the QPU's output is independently checkable there, and it checks out. Where the ladder converges and the QPU disagrees outside tolerance, the cell is REFUTED.

**It cannot** certify correctness where contraction itself is intractable. Contraction cost grows exponentially in the worst case; past a circuit family's contractibility edge, no contraction at any budget the program can name settles the output, and the honest verdict is the third one C-1 names: UNCHECKABLE-BY-ANYONE. (Naming note for the owner: the charter's verdict set is CONFIRMED, REFUTED, PARTIAL; C-1's third verdict and Section 1.5's UNTESTABLE AS STATED are cousins, not twins. UNTESTABLE AS STATED means the claim lacks the definitions to be tested. UNCHECKABLE-BY-ANYONE means the definitions are fine and the checking itself is beyond classical reach. This draft keeps both terms, each in its own section, and flags the pair for the owner's naming ruling rather than silently merging them.) The audit also cannot indict a QPU from an unconverged ladder: a disagreement at a bond dimension where the ladder is still moving is a statement about the contraction, not the machine, and grades PARTIAL at best.

**The edge is the result.** The map's boundary, the circuit size and depth at which independent checkability dies, is itself the publishable product. Finding it is not a failure of the method.

### 2.2 Protocol elements, pre-registered before any HPC hour

Per C-1's own blocker line, the audit protocol is fixed on paper first: (1) the contraction method (MPS or PEPS class, named); (2) the bond-dimension ladder (the rungs, in order, and the convergence rule that stops the climb); (3) the agreement metric and its tolerance, sealed per family; (4) the first family, chosen for contractibility, not drama. The Alpha Rain family is the natural first subject (predictions and hardware results already in hand). A family chosen wrong burns the whole budget proving nothing; the choice and its reasoning are part of the sealed protocol, not a footnote after.

### 2.3 Where the big classical access enters: NOT YET HELD

- **LuxProvide (MeluXina):** the single most LuxProvide-native concept in the round, and access is NOT GRANTED. Status on the record: INITIATE replied 2026-12-04; the form is submitted; the meeting is not yet booked. Every MeluXina leg in this protocol is conditional on that access, and the founded-2022 eligibility window closing during 2027 is the clock on it. One blur is kept out by rule: MeluXina is a classical HPC. Its integrated quantum side is simulator-class resource, and a contraction or simulation run there never settles a question about hardware behavior; only the hardware legs (Section 1) speak about hardware.
- **TPU Research Cloud:** the leverage map names TPUs as shaped for exactly this contraction work, and its only recorded blocker (unfinished Google billing) closed on 2026-12-04. Status: express-interest NOT YET FILED; the owner files it. Its terms require results be shared publicly, which runs in the charter's direction. Until the express-interest is filed and answered, TPU capacity is access NOT YET HELD and no C-1 schedule may assume it.

Until one of those doors opens, C-1 flies only at house scale: the near field, the protocol paper, and the first family prepared. That is the cheapest load-bearing posture in the program, and it is the one this draft registers.

---

## 3. THE 3a PILOT: NOT ADOPTED (OWNER RULING, 2026-12-04)

**Ruled 2026-12-04 ~22:48 EST: the 3a pilot does not fly.** Flight 3 flies whole after the RCCX batch rework, as chartered; the standing IBM spend gate stands unamended. This section is retained as the record of the proposal and its ruling. One piece survives the ruling on its own merit: the no-backfill rule in Section 3.3 is adopted into Flight 3's protocol whenever it flies (a forecast reconstructed after the fact is a story, not a forecast).

### 3.1 Scope

Flight 3 in the charter is forecast calibration: can an operator predict, before spending quota, which jobs are worth running. The charter sequences it after the RCCX batch rework. The HL set argues, from three independent directions (Plumb's M3, Codex's quota-worthiness design, DeepSeek's depth-failure threshold), that a MICRO-priced pilot exists now. Flight 3a would: score three forecasters (ESP per Nishio et al. 2020; Qiskit Aer noise-model forecasts; a stated naive rule) against the house's circuit outcomes on Heron r2, and run a mirror-circuit depth ladder that puts the house's depth diagnosis itself on trial, discriminating depth from routing and readout effects. The publishable calibration dataset over months (Flight 3b) stays after the RCCX rework, exactly as chartered. Only the pilot moves.

### 3.2 The cap

Total IBM spend for 3a: at most 1.5 RU of the remaining 4.266729 RU, simulator-costed first, so the hardware leg fires only on cells the simulator says are decisive. (Source note: Plumb's cap is 1.5 RU; Codex's is 1 RU. The synthesis recommends 1.5. The owner rules the number; both figures are printed here so the ruling is informed.)

### 3.3 The no-backfill rule

Past runs count toward 3a's scoring only if their calibration snapshots were saved at fire time. A forecast reconstructed after the fact, from today's calibration data, about yesterday's run is not a forecast; it is a story. Runs without fire-time snapshots are context, not scored cells. This rule is Plumb's, adopted into the synthesis, and it binds the reference set in Section 1.2 the same way.

### 3.4 The collision, printed plainly

The house's standing gate says: no further IBM hardware spend until the free error-pattern analysis (Run 002 hardware results) and the decisive RCCX batch, with predictions pre-filed, have landed, and PR-1 to PR-11 gate any IBM spend. Flight 3a spends up to 1.5 RU before the RCCX rework completes. Adopting 3a therefore amends the gate; it does not sneak under it. The amendment, if the owner rules it, should be written as one: 3a's capped spend is carved out of the gate because its whole purpose is measuring whether hardware spend is predictable, which is the knowledge the gate itself is protecting. If the owner does not rule it, 3a waits, and Flight 3 flies whole after the rework as chartered. Either ruling leaves this document valid; only this section's status line changes.

### 3.5 What 3a's dataset would settle

Whether the house's hardware spend is predictable at all, per circuit, all-or-nothing (six circuits are too few for a correlation claim, so the bar is per-circuit: each forecaster's sealed call on each circuit is right or wrong, and the score is the count). That number then prices everything downstream: Karat's circuit-design flight seals its predictions with 3a's calibration as its prior (the synthesis sequences that flight after 3a for exactly this reason), and the quota-worthiness rule, if one forecaster earns it, becomes a standing house instrument.

---

## 4. PUBLICATION SHAPE

The published artifact for each campaign batch contains, in one public place, at $0 lanes:

1. **The protocol** (this document, as ruled, with its ruling date).
2. **The claim**, quoted from its source, with the source named.
3. **The sealed prediction file**, complete, with its hash and its public commitment timestamp.
4. **The raw counts**, per cell, unprocessed, with backend calibration identifiers.
5. **The verdict**, per cell and for the campaign, computed by the rules sealed in advance, with the numbers and the conditions.
6. **The code** anyone needs to rerun the analysis from the raw counts to the verdict.

The output format is the scorecard shape the Social lane filed for the Rig (one table: claim, sealed band, measured value, verdict, cost), because a verdict a reader cannot check in one screen is a press release, not a proof.

**The timestamp rule, stated once and binding on every section above:** the prediction file's public timestamp precedes every run it judges. A run fired before its prediction sealed is excluded from scoring, the exclusion is printed in the artifact, and the run's counts are published anyway as unscored context. There is no exception, including for runs the house is confident about; confidence is what the seal is for.

**Scrubbed flights.** An inconclusive run is logged, its cause named, and it does not count (charter). The log entry publishes with the batch artifact, not in a separate place where it can be missed.

---

## Appendix A. Number provenance

| Figure | Value | Source |
|---|---|---|
| IBM RU remaining | 4.266729 RU (5.733271 consumed of 10 monthly) | IBM's counter, 2026-12-04, via the house record |
| Trust bound | Simulator predictions trustworthy to about depth 12, an upper bound | House IBM record, Runs 001 to 006 (Horizon filing) |
| Tuna-17 cap | 2,048 shots per job | Live Quantum Inspire account (leverage map; supersedes the catalogue figure) |
| Run 002 | 12 of 12 PASS, hardware-verified | House IBM record |
| Run 005 | Agreement 643 of 643; Eve QBER 0.2669 vs 0.25 design | House IBM record |
| Run 006 | Worst deviation 0.0152 inside the 0.025 bar | House IBM record |
| Runs 003 and 004 | 0 of 8 on marrakesh and on kingston re-fires | House IBM record |
| 3a cap | 1.5 RU proposed (Codex: 1 RU) | HL Synthesis Section 2 (Plumb M3, Codex) |
| Strawman Hunt IBM cap | TO BE SET BY OWNER | No figure in the record |
| Tuna-17 jobs per circuit | TO BE SET BY OWNER | No figure in the record |

## Appendix B. Contradictions and open reconciliations in the sources

1. **Quantum Inspire shot cap.** The research catalogue figure (above 100,000 shots per job) contradicts the live account (2,048). The record has already caught and corrected this; the live account governs, and this draft uses 2,048.
2. **The 3a cap.** Plumb says at most 1.5 RU; Codex says at most 1 RU. The synthesis recommends 1.5 without noting the disagreement. Both figures are printed in Section 3.2 for the owner's ruling.
3. **Flight 3 sequencing.** The charter sequences Flight 3 after the RCCX batch rework; the HL Synthesis recommends flying the 3a pilot before the rework completes, which collides with the standing no-hardware-spend gate. Unresolved by design: it is the owner's ruling, and Section 3 carries it as PROPOSED, NOT ADOPTED.
4. **The fourth verdict's name.** The charter's set is CONFIRMED, REFUTED, PARTIAL. The HL set adds UNTESTABLE AS STATED (a claim-side failure); Horizon C-1 adds UNCHECKABLE-BY-ANYONE (a checking-side failure). The sources use them interchangeably in places; they are not the same condition. Section 2.1 keeps both and flags the pair for a naming ruling.
5. **Round ranking drift.** Cross-examination pass 1 placed the depth-44 boss fight in the strongest three; pass 2, on the merged list, demoted it to fourth as the most contingent object in the round. Not an error, but anyone quoting pass 1 without pass 2 overstates the boss fight's standing. This draft follows pass 2.


---

## Amendment 1 — 2026-12-05 (owner ruling): claim wording and seal venue

Appended 2026-12-05 by the chair on the owner's ruling in the main chat ("Rule today's five as recommended," 07:18 EST). This amendment adds to the draft above; it rewrites nothing in it. The draft remains UNSEALED.

**Claim wording (Decision 4, adopting Rook's preflight flag of 2026-12-05-0107).** The claim this registration will seal is **forecast calibration per backend**: each backend is graded against its own sealed band, and the sealed verdict speaks to how well each backend's outcomes match the predictions made for that backend. The draft's earlier framing, under which per-backend bands might be read as proving the backends equivalent to each other, is superseded by this amendment: per-backend grading cannot carry an equivalence claim. **Backend equivalence is not part of this seal.** If it is tested at all, it is registered separately, later, under its own registration with a named common estimand and a pre-set equivalence margin.

**Seal commitment venue (Decision 5).** When the remaining gates clear, the seal is committed dually: a dated public file on the house GitHub, and the timestamped filing in the Karat exchange. Neither venue alone is the commitment; the pair is.

**Jobs per circuit (Decision 3, recorded here because Appendix A carries the figure as TO BE SET BY OWNER).** Now set by the owner, 2026-12-05: one job per circuit at the full 2,048-shot cap, 51 jobs, for the Quantum Inspire arm. Appendix A's row stands as written-at-the-time; this amendment is the setting of record.

**What still gates the seal, unchanged:** the Tuna-17 calibration snapshot, the per-cell executability check against Tuna-17, and the timestamp rule stated in the body above. No run fires before its prediction seals.
