#!/usr/bin/env python3
"""Build HOUSE-RIG-RESULTS-2026-12-05.md from the scores JSON.

The published object is the cross-backend calibration table (design
Section 4): 51 rows x columns A-D; each scored cell carries its sealed
band, its measured value, and its verdict. Column A prints
PENDING-INSTALL in every cell.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent

SEAL_HASH = "08159839a82615c7ff7704f6b66d2db966cda7d0559b5b80873f945bd3baf064"
JSON_HASH = "5f848d43b7c1a6d2718680de739265cdfdfdd567fa2d7c5102e3a50acb8902de"


def cell_txt(entry):
    if entry is None:
        return "—"
    v = entry["verdict"]
    if v in ("CONFIRMED", "REFUTED", "PARTIAL"):
        return f"{entry['measured']:.3f} — {v}"
    return v


def main() -> int:
    scores = json.loads((HERE / "house-rig-scores-2026-12-05.json").read_text())
    seal = json.loads((HERE / "HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.json").read_text())
    summ = scores["summary"]
    L = []
    L.append("# HOUSE RIG — RESULTS (chair's version), 2026-12-05")
    L.append("")
    L.append("**Flight:** House Rig — forecast calibration per backend "
             "(Amendment 1 wording). Governing: "
             "`HOUSE-RIG-FLIGHT-DESIGN-2026-12-05.md`; "
             "`VERDICT-RIG-PREREGISTRATION-2026-12-04.md` incl. "
             "Amendment 1. Claim: each backend is graded against the band "
             "sealed for that backend. **Backend equivalence is not "
             "claimed.**")
    L.append("")
    L.append("## Seal and commitment receipts")
    L.append("")
    L.append(f"- Sealed predictions file: "
             f"`HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.md`, sealed "
             f"{seal['sealed_at_et']} — **SHA-256 `{SEAL_HASH}`**.")
    L.append(f"- Machine twin: `HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.json`, "
             f"SHA-256 `{JSON_HASH}` (embedded in the sealed file; the "
             "scorer verified both hashes before scoring).")
    L.append("- Commitment venue 1 — house GitHub (public): "
             "`professorsresearch/professorsresearch`, file "
             "`proof-mission/seals/HOUSE-RIG-SEAL-COMMITMENT-2026-12-05.md`, "
             "commit `69a90a38e1f05e66f7f482d03155c33a7b35e581` "
             "(2026-12-05T19:19:09Z), read back and verified after the "
             "write. https://github.com/professorsresearch/professorsresearch/blob/main/proof-mission/seals/HOUSE-RIG-SEAL-COMMITMENT-2026-12-05.md")
    L.append("- Commitment venue 2 — Karat exchange (Drive updates lane, "
             "folder 1Weer1C2L7RadrjSk3hvs0VhWOKvj8vZz): sealed .md file "
             "id `1e4veTx7wCW5nkMSjzGtnt5kzfuH37YzT` (created "
             "2026-12-05T19:19:24Z, 56,019 B); sealed .json id "
             "`1abxflQsQeLc7e1HCrMmuxpcCT8W2nj38` (19:19:33Z, 77,283 B); "
             "commitment note id `111O2J1HFaSbq_cZ1hj7ndCOxwV_oxRMq` "
             "(19:19:35Z, 1,419 B). Mirrored to Myth "
             "`C:\\own-ai\\karat-vesper-exchange\\updates\\` the same "
             "minute; sizes verified identical on all three copies.")
    L.append("- Both commitments precede every scored run in this build "
             "(first scored runs began 2026-12-05T19:20Z). The forecaster "
             "pass (QX emulator, 2026-12-05, 1,024 shots/circuit) "
             "precedes the seal by design — it is the forecaster of "
             "record, not a scored run.")
    L.append("")
    L.append("## Per-backend calibration summary")
    L.append("")
    L.append("| Column | Backend | Shots/circuit | Scored cells | In band (CONFIRMED) | PARTIAL | REFUTED | UNTESTABLE AS STATED | No result |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    names = {"B": "QI Ry emulator (id 5)", "C": "QI QX emulator (id 1)",
             "D": "IBM simulators — local Qiskit Aer"}
    shots = {"B": 1024, "C": 2048, "D": 2048}
    for c in "BCD":
        s = summ[c]
        scored = sum(v for k, v in s.items() if k != "NO RESULT")
        L.append(f"| {c} | {names[c]} | {shots[c]} | {scored} | "
                 f"{s.get('CONFIRMED', 0)} | {s.get('PARTIAL', 0)} | "
                 f"{s.get('REFUTED', 0)} | {s.get('UNTESTABLE AS STATED', 0)} "
                 f"| {s.get('NO RESULT', 0)} |")
    L.append("| A | Myth CUDA-Q / cuQuantum | 2,048 planned | 0 | — | — | — | — | — |")
    L.append("")
    L.append("Column A prints **PENDING-INSTALL** in every cell: CUDA-Q / "
             "cuQuantum are not installed yet (Plumb's commission, Dec 6). "
             "Its bands are sealed at the planned 2,048 shots; its "
             "rig-state record is explicitly incomplete and is completed "
             "by a dated seal addendum after the install lands.")
    L.append("")
    L.append("## Rig-state records (at seal time; full text in the sealed file)")
    L.append("")
    for c in "ABCD":
        r = seal["rig_state_records"][c]
        L.append(f"- **Column {c} — {r['backend']}.**")
        for k, v in r.items():
            if k in ("backend", "platform_record_at_seal"):
                continue
            L.append(f"  - {k}: {v}")
        pr = r.get("platform_record_at_seal")
        if pr:
            keep = {kk: pr[kk] for kk in ("id", "name", "identifier",
                    "is_hardware_as_reported", "infrastructure_as_reported",
                    "status_at_capture", "nqubits", "max_number_of_shots")
                    if kk in pr}
            L.append(f"  - platform record at seal: `{json.dumps(keep)}`")
    L.append("")
    L.append("## The honesty line (design Section 3, binding)")
    L.append("")
    L.append("A rig-state record is a **reproducibility anchor** — it "
             "certifies the exact configuration that produced the numbers, "
             "so anyone can rerun the identical test. It is **not** a "
             "hardware calibration snapshot and does not carry that "
             "evidentiary weight. The claim this flight supports is a "
             "**methods claim** — that sealed forecasts calibrate against "
             "these simulator backends, per backend — never a hardware "
             "claim. Backend equivalence is not claimed and is never "
             "inferred from within-band passes.")
    L.append("")
    L.append("## Cross-backend calibration table")
    L.append("")
    L.append("Each scored cell: measured value — verdict, against the band "
             "sealed for that circuit on that backend (bands in the sealed "
             "file; the machine twin and the scores file "
             "`house-rig-scores-2026-12-05.json` carry every number).")
    L.append("")
    L.append("| Circuit | A — CUDA-Q (PENDING-INSTALL) | B — Ry emulator, 1,024 shots | C — QX emulator, 2,048 shots | D — Aer, 2,048 shots |")
    L.append("|---|---|---|---|---|")
    for key in sorted(scores["cells"]):
        row = scores["cells"][key]
        L.append(f"| {key} | PENDING-INSTALL | {cell_txt(row['B'])} | "
                 f"{cell_txt(row['C'])} | {cell_txt(row['D'])} |")
    L.append("")
    L.append("## Run records")
    L.append("")
    L.append("- Column C: Quantum Inspire jobs via the Phase A harness "
             "(`run_smoke.py`, backend-type-id 1, 2,048 shots); per-family "
             "results files `smoke-results-*.json` in "
             "`proof-mission/verdict-rig/inspire/`, run 2026-12-05 after "
             "the seal commitments. Job IDs are carried in the scores "
             "file per cell.")
    L.append("- Column B: same harness, backend-type-id 5, 1,024 shots "
             "(the backend's cap).")
    L.append("- Column D: `run_aer.py` in "
             "`proof-mission/verdict-rig/house-rig/` — AerSimulator, "
             "seed_simulator 20261205, 2,048 shots, the frozen OpenQASM "
             "3.0 exports; results in `aer-results-20261205T192057Z.json`. "
             "No IBM Quantum platform job was submitted (no chair-side "
             "IBM session exists; the re-fire hold on IBM hardware is "
             "untouched).")
    L.append("- No job of any kind was submitted to Tuna-17, Tuna-9, or "
             "Tuna-5. No spend occurred anywhere in this build.")
    L.append("")
    dest = HERE.parent.parent / "HOUSE-RIG-RESULTS-2026-12-05.md"
    dest.write_text("\n".join(L) + "\n")
    print(f"wrote {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
