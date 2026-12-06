#!/usr/bin/env python3
"""Generate the SEALED House Rig predictions file (chair's version).

Governing documents:
  - HOUSE-RIG-FLIGHT-DESIGN-2026-12-05.md (the flight design)
  - VERDICT-RIG-PREREGISTRATION-2026-12-04.md + Amendment 1
    (claim wording: forecast calibration per backend; backend
    equivalence is NOT claimed and is not part of this seal)

The forecaster of record is the QX-emulator full pass of 2026-12-05
(1,024 shots/circuit; full-pass-results-20261205T050514Z.json) with the
pre-registration band rule, exactly as in PREDICTIONS-DRAFT.md:
  center p = QX estimate; s_N = sqrt(p(1-p)/N) at the column's shot
  count N; half-width h = max(0.030, 2.2*s_N); band = [p-h, p+h]
  clamped to [0, 1]. Run-006 carries the house deviation metric with
  band [0, max(0.040, dev_QX + 0.025)], identical across columns by
  construction (printed on the file's face).

Columns:
  A  Myth CUDA-Q / cuQuantum -- PENDING-INSTALL (Plumb installs Dec 6).
     Bands computed at the planned 2,048 shots; rig-state record
     explicitly incomplete; a dated seal addendum completes the column
     after the install lands.
  B  Quantum Inspire -- Ry emulator (backend id 5), 1,024 shots
     (the backend's live cap; the shot-noise floor is recomputed at
     this cap and the recomputation is part of this sealed record).
  C  Quantum Inspire -- QX emulator (backend id 1), 2,048 shots.
  D  IBM simulators -- local Qiskit Aer (qiskit / qiskit-aer in the
     alpha-rain-sim venv), 2,048 shots, fixed seed listed in the
     rig-state record. No chair-side IBM Quantum platform session
     exists (~/.qiskit/qiskit-ibm.json is an empty object), so the
     Aer branch of the design's column D is the one exercised.

Outputs HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.json (machine twin)
and .md (file of record; the .md embeds the SHA-256 of the .json;
the SHA-256 of the .md is the seal hash committed externally).
Also cross-checks the column-C bands against PREDICTIONS-DRAFT.md
(same machinery at the same shot count must reproduce them exactly).
"""
import hashlib
import json
import math
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
INSPIRE = HERE.parent / "inspire"
SIM = Path.home() / "workspace/alpha-rain-sim"
sys.path.insert(0, str(INSPIRE))
from compare_qi_ibm import RUN_DIRS, ibm_reference, probs  # noqa: E402
from make_predictions_draft import HP_DESIGN  # noqa: E402

FULL_PASS = INSPIRE / "full-pass-results-20261205T050514Z.json"
DRAFT = INSPIRE / "PREDICTIONS-DRAFT.md"
AER_SEED = 20261205

COLUMNS = {
    "A": {"backend": "Myth CUDA-Q / cuQuantum (house lane)", "shots": 2048,
          "state": "PENDING-INSTALL"},
    "B": {"backend": "Quantum Inspire Ry emulator (backend id 5)", "shots": 1024,
          "state": "SEALED"},
    "C": {"backend": "Quantum Inspire QX emulator (backend id 1)", "shots": 2048,
          "state": "SEALED"},
    "D": {"backend": "IBM simulators -- local Qiskit Aer", "shots": 2048,
          "state": "SEALED"},
}

VERDICT_MAP = (
    "CONFIRMED if the measured value falls inside the band; REFUTED if its "
    "entire 95 percent interval (m +/- 1.96s at the shots actually spent) "
    "lies outside the band; PARTIAL if it falls outside but the interval "
    "overlaps the band; UNTESTABLE AS STATED only as declared in the "
    "prediction file itself, per pre-registration Section 1.5."
)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def band(p, n):
    s = math.sqrt(p * (1 - p) / n)
    h = max(0.030, 2.2 * s)
    return max(0.0, p - h), min(1.0, p + h), s, h


def qi_backend_records():
    """Live rig-state capture for the two QI columns (read-only)."""
    from quantuminspire.api import Api
    api = Api()
    out = {}
    for bt in api.get_backend_types():
        if not isinstance(bt, dict):
            bt = bt.model_dump() if hasattr(bt, "model_dump") else vars(bt)
        if bt["id"] in (1, 5):
            out[bt["id"]] = {
                "id": bt["id"], "name": bt["name"],
                "identifier": bt["identifier"],
                "is_hardware_as_reported": bt["is_hardware"],
                "infrastructure_as_reported": bt["infrastructure"],
                "status_at_capture": str(bt["status"]),
                "nqubits": bt["nqubits"],
                "default_number_of_shots": bt["default_number_of_shots"],
                "max_number_of_shots": bt["max_number_of_shots"],
                "gateset": bt["gateset"],
                "description": bt["description"],
            }
    return out


def main() -> int:
    qi = json.loads(FULL_PASS.read_text())
    backends = qi_backend_records()
    import qiskit
    import qiskit_aer
    now_utc = datetime.now(timezone.utc)
    now_et = now_utc.astimezone(ZoneInfo("America/New_York"))

    cells = {}
    for key, rec in sorted(qi["circuits"].items()):
        run_dir, case = key.split("/", 1)
        assert rec.get("status") == "completed" and rec.get("counts"), key
        cq = INSPIRE / f"{run_dir}/{case}.cq"
        qasm = SIM / RUN_DIRS[run_dir] / "qasm" / f"{case}.qasm"
        if run_dir == "run-005-phone":
            qi_p, _ = probs(dict(rec["counts"]))
            p = qi_p.get("00", 0.0) + qi_p.get("11", 0.0)
            metric = ("Agreement probability P(Alice == Bob) for this pair "
                      "circuit, in (Bob, Alice) key space")
            kind = "probability"
        elif run_dir == "run-006-headphones":
            qi_p, _ = probs({k[::-1]: v for k, v in rec["counts"].items()})
            dev = max(abs(qi_p.get(k, 0.0) - v) for k, v in HP_DESIGN.items())
            metric = ("Deviation figure: max over the four outcomes of "
                      "|P_measured - P_design| against the graded Aer design "
                      "probabilities; the house bar is 0.025")
            kind = "deviation"
            p = dev
        elif run_dir == "run-004-mechatronic":
            ibm_p, _ = probs(ibm_reference(run_dir, case))
            marked = sorted(k for k, v in ibm_p.items() if v >= 0.10)
            qi_p, _ = probs({k[::-1]: v for k, v in rec["counts"].items()})
            p = sum(qi_p.get(k, 0.0) for k in marked)
            metric = ("P(find): total probability of the marked-index cells "
                      f"({', '.join(marked)} in house key convention; design "
                      f"P(find) 0.9453, stored-Aer marked mass "
                      f"{sum(ibm_p[k] for k in marked):.3f})")
            kind = "probability"
        else:
            ibm_p, _ = probs(ibm_reference(run_dir, case))
            design = max(ibm_p, key=ibm_p.get)
            qi_p, _ = probs({k[::-1]: v for k, v in rec["counts"].items()})
            p = qi_p.get(design, 0.0)
            metric = (f"Success probability: P(outcome {design}), the "
                      f"design-dominant outcome (stored IBM Aer reference, "
                      f"P {ibm_p[design]:.3f}; house key convention)")
            kind = "probability"
        col = {}
        for cname, cdef in COLUMNS.items():
            n = cdef["shots"]
            if kind == "deviation":
                top = max(0.040, p + 0.025)
                col[cname] = {"shots": n, "band": [0.0, round(top, 4)],
                              "center_deviation_qx": round(p, 4),
                              "s": None, "h": None, "state": cdef["state"]}
            else:
                lo, hi, s, h = band(p, n)
                col[cname] = {"shots": n, "band": [round(lo, 4), round(hi, 4)],
                              "center": round(p, 4), "s": round(s, 5),
                              "h": round(h, 4), "state": cdef["state"]}
        cells[key] = {
            "circuit": case, "run_dir": run_dir, "metric": metric,
            "metric_kind": kind,
            "cqasm_sha256": sha256(cq), "qasm_sha256": sha256(qasm),
            "columns": col,
        }

    rig = {
        "A": {
            "backend": "House simulator lane: CUDA-Q / cuQuantum on Myth",
            "machine": "Myth -- RTX 3080 10 GB, NVIDIA driver 617.42, "
                       "WSL2 Ubuntu-24.04",
            "state": "INCOMPLETE -- CUDA-Q and cuQuantum are NOT installed "
                     "yet (Plumb's commission installs them 2026-12-06). "
                     "Versions, exact environment, and seed discipline are "
                     "recorded by the dated seal addendum that completes "
                     "this column after the install lands. Planned shots: "
                     "2,048 per circuit; planned seed discipline: fixed "
                     "seeds, listed in the addendum.",
        },
        "B": {
            "backend": "Quantum Inspire Ry emulator (backend id 5)",
            "platform_record_at_seal": backends.get(5),
            "access_date": now_et.strftime("%Y-%m-%d"),
            "shots": 1024,
            "seed_discipline": "NOT EXPOSED by the platform -- no seed "
                               "control is offered for this backend; the "
                               "absence is printed, not papered over.",
            "classification_note": "The platform API reports this backend "
                "with is_hardware = true and identifier 'Rydberg'. The "
                "house record (Phase A, 2026-12-04) classifies it as an "
                "emulator/simulator: it is the platform's Rydberg-atom "
                "emulator, named an emulator, and no Tuna hardware is "
                "involved. The flag is printed here exactly as reported "
                "so the record carries both.",
            "executability_note": "The family's gate set is H, T, Tdag, "
                "CNOT. The Ry gateset as reported lists T but not Tdag; "
                "the backend's compiler configuration carries "
                "decomposers. Executability of Tdag-bearing circuits on "
                "this backend is therefore not asserted at seal time: "
                "if the platform refuses a circuit at compilation, that "
                "cell is scored UNTESTABLE AS STATED under pre-"
                "registration Section 1.5(c) with the platform error "
                "printed in the results file (an executability "
                "determination; no counts exist for such a cell).",
        },
        "C": {
            "backend": "Quantum Inspire QX emulator (backend id 1)",
            "platform_record_at_seal": backends.get(1),
            "access_date": now_et.strftime("%Y-%m-%d"),
            "shots": 2048,
            "seed_discipline": "NOT EXPOSED by the platform -- no seed "
                               "control is offered for this backend; the "
                               "absence is printed, not papered over.",
        },
        "D": {
            "backend": "IBM simulators -- local Qiskit Aer",
            "environment": f"qiskit {qiskit.__version__}, qiskit-aer "
                           f"{qiskit_aer.__version__}, in "
                           "~/workspace/alpha-rain-sim/venv on the chair "
                           "VM (this machine), running the frozen "
                           "OpenQASM 3.0 exports",
            "access_date": now_et.strftime("%Y-%m-%d"),
            "shots": 2048,
            "seed_discipline": f"FIXED -- AerSimulator seed_simulator = "
                               f"{AER_SEED} for every circuit in the "
                               "column.",
            "route_note": "The IBM Quantum platform route was not used: "
                          "no chair-side IBM session exists "
                          "(~/.qiskit/qiskit-ibm.json is an empty "
                          "object). This column is the Aer branch of "
                          "the design's column D (Aer is IBM's "
                          "simulator library). No IBM job of any kind "
                          "was submitted.",
        },
    }

    seal = {
        "flight": "House Rig (chair's version) -- forecast calibration "
                  "per backend",
        "sealed_at_et": now_et.strftime("%Y-%m-%d %H:%M:%S %Z"),
        "sealed_at_utc": now_utc.isoformat(),
        "governing": ["HOUSE-RIG-FLIGHT-DESIGN-2026-12-05.md",
                      "VERDICT-RIG-PREREGISTRATION-2026-12-04.md "
                      "(incl. Amendment 1)"],
        "claim": "Forecast calibration per backend: each backend is "
                 "graded against the band sealed for that backend. "
                 "Backend equivalence is NOT claimed and is not part "
                 "of this seal (Amendment 1).",
        "forecaster": "QI QX-emulator full pass, 2026-12-05, 1,024 "
                      "shots per circuit "
                      "(full-pass-results-20261205T050514Z.json), plus "
                      "the pre-registration band rule. Classical cost: "
                      "house hardware, $0.",
        "band_rule": "center p = QX estimate; s_N = sqrt(p(1-p)/N) at "
                     "the column's shot count N; half-width "
                     "h = max(0.030, 2.2*s_N); band = [p-h, p+h] "
                     "clamped to [0, 1]. Run-006 deviation band: "
                     "[0, max(0.040, dev_QX + 0.025)], identical "
                     "across columns by construction.",
        "shot_noise_floor_recomputation": {
            "note": "s is maximal at p = 0.5. Where a column's shot "
                    "count differs from 2,048 the floor is recomputed "
                    "at that count; the recomputation is part of this "
                    "sealed record.",
            "per_column": {
                c: {"shots": d["shots"],
                    "s_max": round(math.sqrt(0.25 / d["shots"]), 5),
                    "two_s_max": round(2 * math.sqrt(0.25 / d["shots"]), 5)}
                for c, d in COLUMNS.items()},
            "untestable_check": "Pre-registration Section 1.5(b): a "
                "cell is UNTESTABLE on precision grounds if s cannot "
                "be made smaller than half the sealed band's width "
                "(= h). Here h >= 2.2*s_N > s_N in every cell of "
                "every column, so no cell is UNTESTABLE on precision "
                "grounds.",
        },
        "rig_state_records": rig,
        "verdict_mapping_field7": VERDICT_MAP,
        "cells": cells,
    }

    json_path = HERE / "HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.json"
    json_path.write_text(json.dumps(seal, indent=2) + "\n")
    json_hash = sha256(json_path)

    # ---- markdown file of record ----
    L = []
    L.append("# HOUSE RIG — SEALED PREDICTIONS (chair's version)")
    L.append("")
    L.append(f"**Sealed:** {seal['sealed_at_et']} ({seal['sealed_at_utc']} UTC), "
             "before any run in this build. The SHA-256 of this file is the "
             "seal hash, committed dually per the owner's ruling of "
             "2026-12-05: a dated public file on the house GitHub "
             "(professorsresearch/professorsresearch) and a timestamped "
             "filing in the Karat exchange. Commitment receipts are printed "
             "in the flight's results file.")
    L.append("")
    L.append("**Governing documents:** `HOUSE-RIG-FLIGHT-DESIGN-2026-12-05.md`; "
             "`VERDICT-RIG-PREREGISTRATION-2026-12-04.md` including "
             "Amendment 1.")
    L.append("")
    L.append("**Claim under test (Amendment 1 wording):** forecast "
             "calibration per backend — each backend is graded against the "
             "band sealed for that backend. **Backend equivalence is not "
             "claimed and is not part of this seal.**")
    L.append("")
    L.append(f"**Forecaster of record (field 6, every cell):** {seal['forecaster']}")
    L.append("")
    L.append(f"**Band rule:** {seal['band_rule']}")
    L.append("")
    L.append("**Shot counts per column (field 5):** A — 2,048 planned "
             "(PENDING-INSTALL) · B — 1,024 (the Ry emulator's live cap; "
             "floor recomputed below) · C — 2,048 · D — 2,048.")
    L.append("")
    snf = seal["shot_noise_floor_recomputation"]["per_column"]
    L.append("**Shot-noise floor recomputation (part of this sealed "
             "record):** s is maximal at p = 0.5 — "
             + " · ".join(f"column {c}: N = {v['shots']}, s_max = "
                          f"{v['s_max']:.5f}, 2s_max = {v['two_s_max']:.5f}"
                          for c, v in snf.items())
             + ". " + seal["shot_noise_floor_recomputation"]["untestable_check"])
    L.append("")
    L.append("**Verdict mapping (field 7, every cell):** " + VERDICT_MAP)
    L.append("")
    L.append(f"**Machine twin:** `HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.json`, "
             f"SHA-256 `{json_hash}` — generated from the same data in the "
             "same pass; the scorer verifies this hash before scoring.")
    L.append("")
    L.append("## Rig-state records (field 2 anchors, captured at seal time)")
    L.append("")
    L.append("A rig-state record is a **reproducibility anchor**: it "
             "certifies the exact configuration that produced the numbers, "
             "so anyone can rerun the identical test. It is **not** a "
             "hardware calibration snapshot and does not carry that "
             "evidentiary weight. The claim this flight supports is a "
             "methods claim — that sealed forecasts calibrate against "
             "these simulator backends, per backend — never a hardware "
             "claim.")
    L.append("")
    for c in "ABCD":
        r = rig[c]
        L.append(f"### Column {c} — {r['backend']}")
        L.append("")
        for k, v in r.items():
            if k == "backend":
                continue
            if k == "platform_record_at_seal" and isinstance(v, dict):
                keep = {kk: v[kk] for kk in
                        ("id", "name", "identifier",
                         "is_hardware_as_reported",
                         "infrastructure_as_reported",
                         "status_at_capture", "nqubits",
                         "default_number_of_shots", "max_number_of_shots")
                        if kk in v}
                L.append(f"- platform record at seal: `{json.dumps(keep)}`")
            else:
                L.append(f"- {k}: {v}")
        L.append("")
    L.append("## Cells")
    L.append("")
    L.append("Fields 1, 3, 6, 7 are shared per circuit and printed once; "
             "fields 2, 4, 5 are per column. Field 6 is the forecaster of "
             "record (header); field 7 is the verdict mapping (header).")
    L.append("")
    for key in sorted(cells):
        cell = cells[key]
        L.append(f"### {key}")
        L.append("")
        L.append(f"1. **Circuit:** {cell['circuit']} — SHA-256 of the frozen "
                 f"cQASM definition: `{cell['cqasm_sha256']}`; of the source "
                 f"OpenQASM 3.0 export: `{cell['qasm_sha256']}`.")
        L.append(f"3. **Metric:** {cell['metric']}.")
        L.append("")
        L.append("| Column | Backend (field 2) | Band (field 4) | Center | s | h | Shots (field 5) | State |")
        L.append("|---|---|---|---|---|---|---|---|")
        for c in "ABCD":
            cc = cell["columns"][c]
            lo, hi = cc["band"]
            if cell["metric_kind"] == "deviation":
                center = f"dev_QX {cc['center_deviation_qx']:.3f}"
                s_txt = h_txt = "—"
            else:
                center = f"{cc['center']:.3f}"
                s_txt, h_txt = f"{cc['s']:.4f}", f"{cc['h']:.3f}"
            L.append(f"| {c} | {COLUMNS[c]['backend']} | [{lo:.3f}, {hi:.3f}] "
                     f"| {center} | {s_txt} | {h_txt} | {cc['shots']} | "
                     f"{cc['state']} |")
        L.append("")
    L.append(f"Cells sealed: {len(cells)} circuits × 4 columns "
             "(column A PENDING-INSTALL in every cell).")
    md_path = HERE / "HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.md"
    md_path.write_text("\n".join(L) + "\n")

    # ---- cross-check column C bands against the draft ----
    draft_text = DRAFT.read_text()
    mismatches = []
    for key, cell in cells.items():
        m = re.search(rf"## {re.escape(key)}\n.*?Predicted band:\*\* \[(\d\.\d+), (\d\.\d+)\]",
                      draft_text, re.S)
        if not m:
            mismatches.append((key, "not found in draft"))
            continue
        dlo, dhi = float(m.group(1)), float(m.group(2))
        lo, hi = cell["columns"]["C"]["band"]
        if abs(dlo - lo) > 0.0006 or abs(dhi - hi) > 0.0006:
            mismatches.append((key, f"draft [{dlo}, {dhi}] vs C [{lo}, {hi}]"))
    print(f"sealed {len(cells)} circuits; json {json_path.name}; md {md_path.name}")
    print(f"md sha256: {sha256(md_path)}")
    print(f"draft cross-check: {len(mismatches)} mismatches")
    for mm in mismatches[:10]:
        print("  MISMATCH", mm)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
