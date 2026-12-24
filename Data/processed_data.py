import json
from pathlib import Path
import pandas as pd

#Define folders cleanly using Path 
base_dir = Path("C:/Users/Shashikant Darda/OneDrive/Mutual Funds Analytics/Data/processed")
base_dir.mkdir(parents=True, exist_ok=True)

downloads_dir = Path("C:/Users/Shashikant Darda/Downloads")

files = [
    downloads_dir / "response_1797652196818.json",
    downloads_dir / "scheme  icici bluechip.json",
    downloads_dir / "response_1797653345141.json",
    downloads_dir / "scheme 4.json",
    downloads_dir / "scheme 5.json",
]

# Load JSON files
raw = []
for f in files:
    with open(f, "r", encoding="utf-8") as file:
        raw.append(json.load(file))

metas = [r["meta"][0] if isinstance(r["meta"], list) else r["meta"] for r in raw]

# Save CSVs
master_csv = base_dir / "fund_master.csv"
nav_csv = base_dir / "raw_NAV_data.csv"

pd.DataFrame(metas).to_csv(master_csv, index=False)
pd.concat(
    [pd.DataFrame(r["data"]).assign(scheme_code=m["scheme_code"]) for r, m in zip(raw, metas)]
).to_csv(nav_csv, index=False)

#  Run Data Quality Check
fm = pd.read_csv(master_csv)
nh = pd.read_csv(nav_csv)

check = fm.merge(nh[["scheme_code"]].drop_duplicates(), on="scheme_code", how="left", indicator=True)
missing = check[check["_merge"] == "left_only"]

status = "PASS" if len(missing) == 0 else f"Missing {missing['scheme_code'].tolist()}"

report_lines = [
    "DATA QUALITY REPORT",
    f"Fund master codes: {len(fm)}",
    f"Matched in NAV : {(check['_merge'] == 'both').sum()}",
    f"Missing in NAV : {len(missing)}",
    f"Status: {status}"
]

report_text = "\n".join(report_lines)
print(report_text)

# Save Data Quality Report as .txt
report_path = base_dir / "data_quality_report.txt"
with open(report_path, "w", encoding="utf-8") as f:
    f.write(report_text)