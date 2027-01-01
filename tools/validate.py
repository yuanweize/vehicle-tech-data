"""Offline validation of published aggregate evidence; never interfaces with a car."""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def rows(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def kw_to_ps(kw):
    return kw / 0.73549875

def calculate_kw(torque_nm, rpm):
    return torque_nm * rpm / 9549.3

def validate():
    benchmarks = rows("n20-obd-benchmarks.csv")
    assert len(benchmarks) == 2
    for row in benchmarks:
        assert int(row["rows"]) > 0
        assert abs(kw_to_ps(float(row["max_calculated_kw"])) - float(row["max_calculated_ps"])) < 0.1
    versions = rows("n57-module-versions.csv")
    assert len(versions) == 4 and len({(r["controller"], r["software_slot"]) for r in versions}) == 4
    for row in versions:
        assert row["before"] != row["after"]
        assert all(re.fullmatch(r"\d{3}\.\d{3}\.\d{3}", row[k]) for k in ("before", "after"))
    matrix = rows("ecu-readback-matrix.csv")
    assert len(matrix) == 18
    assert set(r["ecu"] for r in matrix) == {"ZGW2", "SCR", "DME", "DSC2"}
    assert all(r["after"] == r["planned_target"] and r["match"] == "true" for r in matrix)
    assert len({(r["ecu"],r["component_class"],r["component_id"]) for r in matrix}) == len(matrix)
    timeline = rows("diagnostic-timeline.csv")
    assert len(timeline) == 8 and timeline[-1]["acceptance"] == "failed"
    observations = rows("scr-observations.csv")
    lookup = {(r["date_local"], r["metric"]): r for r in observations}
    nonzero = lookup[("2026-12-29", "active_tank_level")]
    assert 0 < int(nonzero["value"]) < int(nonzero["sample_count"])
    assert float(lookup[("2026-12-29", "last_nonzero_active_tank_level")]["value"]) > 0
    assert float(lookup[("2026-12-29", "simultaneous_estimated_mass")]["value"]) == 0
    assert float(lookup[("2026-12-30", "active_tank_level")]["value"]) == 0
    assert "not start inhibit countdown" in lookup[("2026-12-30", "dde_estimated_reductant_range")]["qualifier"]
    status = json.loads((ROOT / "data/n57-acceptance.json").read_text())
    scan = status["postflash_scan"]
    assert scan["total"] == scan["current"] + scan["not_present"] + scan["unknown"]
    assert not status["programming"]["whole_vehicle_upgrade_verified"]
    assert any(c["status"] == "failed" for c in status["checks"])
    manifests = 0
    for name in ("nbt-upstream-release-manifest.json", "nbt-alternative-release-manifest.json"):
        for artifact in json.loads((ROOT / "data" / name).read_text()):
            assert re.fullmatch(r"[a-f0-9]{64}", artifact["sha256"])
            assert artifact["url"].startswith("https://github.com/")
            if "bytes" in artifact:
                assert isinstance(artifact["bytes"], int) and artifact["bytes"] > 0
            manifests += 1
    adapters = rows("nbt-compatibility.csv")
    assert len({a["usb_id"] for a in adapters}) == len(adapters) == 4
    assert all(re.fullmatch(r"[a-f0-9]{4}:[a-f0-9]{4}", a["usb_id"]) for a in adapters)
    install = json.loads((ROOT / "data/nbt-install-observations.json").read_text())
    assert install["physical_runtime_acceptance"].startswith("pending")
    return {"matrix_rows":len(matrix), "timeline_rows":len(timeline), "adapter_rows":len(adapters), "installation_records":len(install["installed"]), "benchmark_rows":len(benchmarks), "module_rows":len(versions), "observation_rows":len(observations), "release_fingerprints":manifests, "acceptance_checks":len(status["checks"])}

if __name__ == "__main__":
    print(json.dumps(validate(), indent=2))
