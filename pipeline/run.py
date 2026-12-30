"""Menjalankan pipeline: CSV mentah -> staging -> marts -> pengecekan kualitas data.

    python pipeline/run.py                # bangun semua tabel lalu cek
    python pipeline/run.py --strict       # gagal juga bila masih ada tabel yang belum dibuat (untuk CI)

Setiap file sql/staging/<nama>.sql dan sql/marts/<nama>.sql berisi satu SELECT dan menjadi tabel <nama>.
Urutan: staging dulu, lalu marts; di dalam folder urut abjad, jadi beri awalan nama bila perlu urutan khusus.
"""
import argparse
import re
import sys
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sql", type=Path, default=ROOT / "sql", help="folder berisi staging/ dan marts/")
    ap.add_argument("--db", type=Path, default=ROOT / "data" / "warehouse.duckdb")
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()

    con = duckdb.connect(str(args.db))
    for path in sorted((ROOT / "data" / "raw").glob("*.csv")):
        # Semua kolom dibaca sebagai teks; mengubah tipe data adalah tugas lapisan staging.
        con.execute(f"CREATE OR REPLACE TABLE raw_{path.stem} AS SELECT * FROM read_csv(?, header=true, all_varchar=true)",
                    [str(path)])
        n = con.execute(f"SELECT count(*) FROM raw_{path.stem}").fetchone()[0]
        print(f"[raw]     raw_{path.stem:<20} {n:>7} baris")

    # Hapus hasil lama supaya file SQL yang sudah dihapus tidak menyisakan tabel.
    for (name,) in con.execute("SELECT table_name FROM duckdb_tables() WHERE NOT starts_with(table_name, 'raw_')").fetchall():
        con.execute(f'DROP TABLE "{name}"')

    for layer in ("staging", "marts"):
        for path in sorted((args.sql / layer).glob("*.sql")):
            try:
                con.execute(f"CREATE TABLE {path.stem} AS\n{path.read_text(encoding='utf-8').strip().rstrip(';')}")
            except duckdb.Error as e:
                sys.exit(f"[{layer}] GAGAL di {path.name}:\n{e}")
            n = con.execute(f"SELECT count(*) FROM {path.stem}").fetchone()[0]
            print(f"[{layer}] {path.stem:<24} {n:>7} baris")

    tables = {r[0] for r in con.execute("SELECT table_name FROM duckdb_tables()").fetchall()}
    failed = todo = 0
    for path in sorted((ROOT / "sql" / "checks").glob("*.sql")):
        sql = path.read_text(encoding="utf-8")
        needs = set(re.search(r"--\s*butuh:\s*(.+)", sql).group(1).replace(" ", "").split(","))
        if needs - tables:
            todo += 1
            print(f"[cek] BELUM  {path.stem} (tabel belum ada: {', '.join(sorted(needs - tables))})")
            continue
        try:
            bad = con.execute(sql).fetchall()
        except duckdb.Error as e:
            bad = [str(e).splitlines()[0]]
        failed += bool(bad)
        print(f"[cek] {'GAGAL' if bad else 'LULUS'}  {path.stem}" + (f" -> {len(bad)} temuan, contoh: {bad[0]}" if bad else ""))
    con.close()
    print(f"\nRingkasan: {failed} gagal, {todo} belum bisa dicek")
    sys.exit(1 if failed or (args.strict and todo) else 0)


if __name__ == "__main__":
    main()
