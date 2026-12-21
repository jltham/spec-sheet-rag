"""Normalise MLPerf Inference v6.0 (JSON) and v6.1 (CSV) summaries into one table: corpus/derived/mlperf.csv.

The two rounds publish different schemas, so field names are mapped explicitly. Per-accelerator throughput is
computed here (result / total accelerators) rather than by the model. Rows where the system name and the
accelerator count disagree are flagged, not silently fixed.
"""
import csv, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "corpus" / "raw"
FIELDS = ["round", "submitter", "availability", "division", "system", "accelerator", "total_accelerators",
          "model", "scenario", "result", "units", "per_accelerator", "has_power", "count_mismatch", "source"]


def _f(x):
    try: return float(x)
    except (TypeError, ValueError): return None


def _mismatch(system: str, n) -> bool:
    m = re.match(r"(\d+)x", system or "")
    return bool(m and n and int(m.group(1)) != int(n))


def rows():
    for r in json.load(open(RAW / "mlperf-inf-v6.0-summary.json")):
        n = r.get("Total Accelerators")
        yield dict(round="v6.0", submitter=r["Submitter"], availability=r["Availability"], division=r["Category"],
                   system=r["Platform"], accelerator=re.sub(r"\s*\(x\d+\)$", "", r.get("Accelerator") or ""),
                   total_accelerators=n, model=r["Model"], scenario=r["Scenario"],
                   result=r.get("Performance_Result"), units=r.get("Performance_Units"),
                   has_power=r.get("has_power"), source="mlperf-inf-v6.0-summary")
    for r in csv.DictReader(open(RAW / "mlperf-inf-v6.1-summary.csv")):
        yield dict(round="v6.1", submitter=r["Organization"], availability=r["Availability"], division=r["Division"],
                   system=r["Platform"], accelerator=r["accelerator_model_name"],
                   total_accelerators=r["total_accelerators"], model=r["Model"], scenario=r["Scenario"],
                   result=r["Result"], units=r["Units"], has_power=r["has_power"], source="mlperf-inf-v6.1-summary")


def main():
    out = []
    for r in rows():
        res, n = _f(r["result"]), _f(r["total_accelerators"])
        r["per_accelerator"] = round(res / n, 3) if res is not None and n else None
        r["count_mismatch"] = _mismatch(r["system"], r["total_accelerators"])
        out.append(r)
    with open(ROOT / "corpus" / "derived" / "mlperf.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(out)
    print(len(out), "rows;", sum(r["count_mismatch"] for r in out), "count mismatches")


if __name__ == "__main__":
    main()
