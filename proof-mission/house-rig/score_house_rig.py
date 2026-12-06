#!/usr/bin/env python3
"""House Rig scorer.

Scores every run cell against its sealed band per VERDICT-RIG-
PREREGISTRATION-2026-12-04.md Section 1.5 and Amendment 1 (forecast
calibration per backend; no equivalence claim is computed or implied).

Before scoring it verifies the seal chain:
  sha256(sealed .md) == the externally committed seal hash, and
  sha256(sealed .json) == the hash embedded in the sealed .md.
If either check fails it stops and prints the failure.

Key mappings (pinned by the Phase A probes; see compare_qi_ibm.py):
  QI columns (B, C): runs 001-004/006 keys are character-reversed into
    house convention; run-005 keys are used as-is in (Bob, Alice) space.
  Aer column (D): raw Qiskit keys; runs 001-004/006 are reversed into
    house convention; run-005 keys are marginalized to their first two
    characters (Bob, Alice), Eve's character summed over.

Metric definitions are re-derived from the same sources the seal
generator used (stored IBM Aer references; HP_DESIGN), so a scored
metric is the sealed metric.

Usage: score_house_rig.py <seal-md> <seal-json> <C-results.json>...
       <B-results.json>... <aer-results.json>
The QI results files are distinguished by their backend_type_id.
"""
import ast
import hashlib
import json
import math
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
INSPIRE = HERE.parent / "inspire"
SIM = Path.home() / "workspace/alpha-rain-sim"
sys.path.insert(0, str(INSPIRE))
from compare_qi_ibm import ibm_reference, probs  # noqa: E402
from make_predictions_draft import HP_DESIGN  # noqa: E402

COMMITTED_MD_HASH = "08159839a82615c7ff7704f6b66d2db966cda7d0559b5b80873f945bd3baf064"
QI = str(SIM / "venv/bin/qi")


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def metric_def(run_dir, case):
    """Return (kind, payload): payload is the design outcome (runs
    001-003), the marked set (run 004), 'agreement' (run 005), or
    'deviation' (run 006)."""
    if run_dir == "run-005-phone":
        return "agreement", None
    if run_dir == "run-006-headphones":
        return "deviation", None
    ibm_p, _ = probs(ibm_reference(run_dir, case))
    if run_dir == "run-004-mechatronic":
        return "marked", sorted(k for k, v in ibm_p.items() if v >= 0.10)
    return "outcome", max(ibm_p, key=ibm_p.get)


def metric_value(kind, payload, p):
    if kind == "outcome":
        return p.get(payload, 0.0), None
    if kind == "marked":
        return sum(p.get(k, 0.0) for k in payload), None
    if kind == "agreement":
        return p.get("00", 0.0) + p.get("11", 0.0), None
    # deviation: also return the achieving outcome for its SE
    dev, arg = 0.0, None
    for k, v in HP_DESIGN.items():
        d = abs(p.get(k, 0.0) - v)
        if d > dev:
            dev, arg = d, k
    return dev, arg


def verdict(m, lo, hi, s):
    if lo <= m <= hi:
        return "CONFIRMED"
    iv_lo, iv_hi = m - 1.96 * s, m + 1.96 * s
    if iv_hi < lo or iv_lo > hi:
        return "REFUTED"
    return "PARTIAL"


_ERR_CACHE = {}


def job_error_text(job_id):
    """Best effort: fetch a failed QI job's error text via the CLI.
    The platform returns no per-job error text (the results lookup
    returns an empty list), so the outcome is sampled once per column
    and cached."""
    if "text" not in _ERR_CACHE:
        try:
            p = subprocess.run([QI, "jobs", "results", str(job_id)],
                               capture_output=True, text=True, timeout=60)
            txt = (p.stdout + p.stderr).strip()
            _ERR_CACHE["text"] = txt[-300:] if txt else "(no text returned)"
        except Exception as e:
            _ERR_CACHE["text"] = f"(lookup failed: {e})"
    return _ERR_CACHE["text"]


def main() -> int:
    seal_md, seal_json = Path(sys.argv[1]), Path(sys.argv[2])
    md_hash = sha256(seal_md)
    if md_hash != COMMITTED_MD_HASH:
        print(f"SEAL CHECK FAILED: sha256(sealed md) = {md_hash} != "
              f"committed {COMMITTED_MD_HASH}")
        return 1
    md_text = seal_md.read_text()
    m = re.search(r"Machine twin:.*?SHA-256 `([0-9a-f]{64})`", md_text, re.S)
    json_hash = sha256(seal_json)
    if not m or m.group(1) != json_hash:
        print(f"SEAL CHECK FAILED: json twin hash {json_hash} != embedded "
              f"{m.group(1) if m else None}")
        return 1
    print(f"seal chain verified: md {md_hash[:16]}... json {json_hash[:16]}...")
    seal = json.loads(seal_json.read_text())

    # merge QI results by backend id; Aer file by its marker
    qi_runs = {1: {}, 5: {}}
    aer = {}
    for path in sys.argv[3:]:
        data = json.loads(Path(path).read_text())
        if "backend_type_id" in data:
            bid = data["backend_type_id"]
            for key, rec in data["circuits"].items():
                qi_runs[bid][key] = rec
        else:
            aer = data["circuits"]
    col_runs = {"B": qi_runs[5], "C": qi_runs[1], "D": aer}

    scores = {}
    summary = {c: {} for c in "BCD"}
    for key in sorted(seal["cells"]):
        cell = seal["cells"][key]
        run_dir, case = key.split("/", 1)
        kind, payload = metric_def(run_dir, case)
        scores[key] = {}
        for col in "BCD":
            band = cell["columns"][col]["band"]
            lo, hi = band
            rec = col_runs[col].get(key)
            entry = {"band": band, "shots_sealed": cell["columns"][col]["shots"]}
            scores[key][col] = entry
            if rec is None:
                entry["verdict"] = "NO RESULT"
                entry["cause"] = "no run record landed for this cell"
            elif rec.get("status") != "completed" or not rec.get("counts"):
                entry["verdict"] = "NO RESULT"
                entry["cause"] = (f"run status {rec.get('status')}; "
                                  f"{rec.get('cli_output') or rec.get('error') or ''}")[:300]
                if col == "B":
                    err = ""
                    if rec.get("job_id"):
                        err = job_error_text(rec["job_id"])
                    entry["verdict"] = "UNTESTABLE AS STATED"
                    entry["cause"] = (f"job {rec.get('job_id')} failed on "
                                      "the Ry emulator; the backend could "
                                      "not execute the circuit as frozen "
                                      "(Section 1.5(c); the seal's "
                                      "executability note names the "
                                      "gateset gap: T listed, Tdag not). "
                                      "Platform error detail: none "
                                      "exposed -- the results lookup "
                                      "returns an empty list (sampled on "
                                      "the column's failed jobs): "
                                      + err)[:700]
            else:
                counts = dict(rec["counts"])
                if run_dir == "run-005-phone":
                    if col == "D":
                        marg = {}
                        for k, v in counts.items():
                            marg[k[:2]] = marg.get(k[:2], 0) + v
                        counts = marg
                    # QI columns: already (Bob, Alice)
                else:
                    counts = {k[::-1]: v for k, v in counts.items()}
                p, n = probs(counts)
                mv, arg = metric_value(kind, payload, p)
                if kind == "deviation":
                    s = math.sqrt(p.get(arg, 0.0) * (1 - p.get(arg, 0.0)) / n)
                else:
                    s = math.sqrt(mv * (1 - mv) / n) if 0 < mv < 1 else 0.0
                entry["measured"] = round(mv, 4)
                entry["n_shots"] = n
                entry["s_measured"] = round(s, 5)
                entry["job_id"] = rec.get("job_id")
                entry["verdict"] = verdict(mv, lo, hi, s)
            summary[col][entry["verdict"]] = summary[col].get(entry["verdict"], 0) + 1

    out = {"seal_md_sha256": md_hash, "seal_json_sha256": json_hash,
           "summary": summary, "cells": scores}
    dest = HERE / "house-rig-scores-2026-12-05.json"
    dest.write_text(json.dumps(out, indent=2))
    for col in "BCD":
        print(f"column {col}: {summary[col]}")
    print(f"wrote {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
