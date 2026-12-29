# House Rig flight packet: 2026-12-05

This folder is the public flight packet for the House Rig forecast calibration test we ran on 2026-12-05, part of the Proof Mission at professorsresearch. The packet holds the sealed predictions, the scores, the results report, the governing pre-registration, and the code that built and scored the flight, so anyone can check the verdicts against the record.

## Contents

- `HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.md`: the sealed predictions, 51 circuits across four backend columns, fixed before any run.
- `HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.json`: the machine-readable twin of the sealed predictions.
- `house-rig-scores-2026-12-05.json`: the per-circuit scores against the sealed bands.
- `HOUSE-RIG-RESULTS-2026-12-05.md`: the results report for the flight.
- `VERDICT-RIG-PREREGISTRATION-2026-12-04.md`: the pre-registration that governs the flight, including Amendment 1.
- `make_house_rig_seal.py`: the code that built the sealed predictions file.
- `run_aer.py`: the code that ran the local simulator column.
- `score_house_rig.py`: the code that scored the runs against the sealed bands.
- `make_results.py`: the code that built the results report from the scores.

Three working files from the run folder are not in this packet: the flight design note, the raw simulator results file, and the Quantum Inspire run log. The verdicts in the results report rest on the scores file above.

## How to verify the seal

1. Download `HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.md` from this folder.
2. Run `sha256sum HOUSE-RIG-PREDICTIONS-SEALED-2026-12-05.md`, or any SHA-256 tool, on the downloaded file.
3. Compare the result with the seal hash published in the commitment file at `proof-mission/seals/HOUSE-RIG-SEAL-COMMITMENT-2026-12-05.md` in this repository: `08159839a82615c7ff7704f6b66d2db966cda7d0559b5b80873f945bd3baf064`. That commitment was committed to this repository on 2026-12-05, before any scored run. If the two hashes match, the predictions in this packet are byte for byte the predictions that were sealed before the runs.
4. The JSON twin works the same way. Its SHA-256 is `5f848d43b7c1a6d2718680de739265cdfdfdd567fa2d7c5102e3a50acb8902de`, also stated in the commitment file.
