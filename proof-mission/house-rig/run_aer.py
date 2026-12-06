#!/usr/bin/env python3
"""House Rig column D runner -- local Qiskit Aer (IBM's simulator library).

Runs the frozen OpenQASM 3.0 exports (the same definitions sealed by
hash in the House Rig predictions file) on AerSimulator with a fixed
seed, 2,048 shots per circuit. No IBM Quantum platform job is
submitted; no IBM hardware is touched. Output shape mirrors
run_smoke.py's results files so the scorer treats every column alike.
Counts are stored RAW (Qiskit key orientation); the scorer applies
the per-column key mapping.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
INSPIRE = HERE.parent / "inspire"
SIM = Path.home() / "workspace/alpha-rain-sim"
sys.path.insert(0, str(INSPIRE))
from compare_qi_ibm import RUN_DIRS  # noqa: E402

SEED = 20261205
SHOTS = 2048


def main() -> int:
    import qiskit
    from qiskit import qasm3
    from qiskit_aer import AerSimulator

    sim = AerSimulator(seed_simulator=SEED)
    out = {"backend": "local-qiskit-aer", "qiskit": qiskit.__version__,
           "seed_simulator": SEED, "shots": SHOTS,
           "ran_at": datetime.now(timezone.utc).isoformat(), "circuits": {}}
    for run_dir, sim_dir in sorted(RUN_DIRS.items()):
        qasm_dir = SIM / sim_dir / "qasm"
        for qf in sorted(qasm_dir.glob("*.qasm")):
            case = qf.stem
            key = f"{run_dir}/{case}"
            rec = {"file": str(qf)}
            out["circuits"][key] = rec
            try:
                qc = qasm3.load(str(qf))
                counts = sim.run(qc, shots=SHOTS).result().get_counts()
                rec["counts"] = {k: int(v) for k, v in counts.items()}
                rec["total_counts"] = sum(rec["counts"].values())
                rec["status"] = "completed"
            except Exception as e:  # file the failure, keep going
                rec["status"] = "failed"
                rec["error"] = f"{type(e).__name__}: {e}"[:500]
            print(f"{key}: {rec['status']}")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = HERE / f"aer-results-{stamp}.json"
    dest.write_text(json.dumps(out, indent=2))
    done = sum(1 for r in out["circuits"].values() if r["status"] == "completed")
    print(f"{done}/{len(out['circuits'])} completed; wrote {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
