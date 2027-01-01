# Vehicle Engineering Data

A public, reproducible reference dataset for independent automotive engineering research, headed by the BMW F11 530d xDrive case. The [personal website](https://yuanweize.github.io/) is the home for articles and tutorials; this repository contains structured evidence, source fingerprints, verification code and diagnostic acceptance criteria.

## Contents
| Path | Purpose |
|---|---|
| `data/ecu-readback-matrix.csv` | All 18 observed four-controller version records |
| `data/diagnostic-timeline.csv` | Dated stages and acceptance outcome |
| `data/n57-module-versions.csv` | Read-back comparison of two relevant controllers |
| `data/scr-observations.csv` | Aggregate diagnostic observations, not synthetic raw logs |
| `data/n20-obd-benchmarks.csv` | Independently calculated public OBD sample peaks |
| `data/nbt-upstream-release-manifest.json` | Historical third-party release fingerprints |
| `data/nbt-alternative-release-manifest.json` | Additional release fingerprints |
| `data/nbt-compatibility.csv` | Historical USB adapter compatibility evidence |
| `data/nbt-install-observations.json` | Installation log outcomes and pending checks |
| `data/n57-acceptance.json` | Diagnosis and recovery gates with evidence status |
| `docs/maintenance.md` | Public export and evidence maintenance contract |
| `docs/provenance.md` | Evidence definitions, limitations, sources |
| `tools/validate.py` | Offline data validation and calculation |
| `tests/test_validate.py` | Regression tests |

Run from the root with Python 3 (standard library only):

```sh
python3 tools/validate.py
python3 -m unittest discover -s tests -v
```

This is not a firmware installer or a live shop. No proprietary firmware, vehicle identifiers, raw vehicle logs, credentials, personal information, or destructive coding instructions are included. Historical manifests do not guarantee current availability or compatibility. Source projects retain their respective licenses; links and fingerprints are not a redistribution license.
