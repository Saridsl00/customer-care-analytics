"""Mengambil sampel acak pesan pelanggan untuk dilabeli manual.

    python llm/sample_untuk_label.py --n 210
Hasil: data/labels/golden_set.csv dengan kolom label kosong. Tidak menimpa file yang sudah ada.
"""
import argparse
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, default=210)
args = ap.parse_args()

out = ROOT / "data" / "labels" / "golden_set.csv"
if out.exists():
    sys.exit(f"{out.name} sudah ada. Pindahkan dulu kalau memang ingin membuat sampel baru.")
df = duckdb.sql(f"""
    SELECT DISTINCT ticket_id, first_message
    FROM read_csv('{(ROOT / "data/raw/tickets.csv").as_posix().replace("'", "''")}', all_varchar=true)
    WHERE customer_id NOT LIKE 'TEST%'
    ORDER BY md5(ticket_id || 'golden') LIMIT {args.n}
""").df()
df["label"] = ""
df.to_csv(out, index=False)
print(f"{len(df)} pesan disimpan di data/labels/{out.name}. Isi kolom label sesuai docs/04_modul_llm.md.")
