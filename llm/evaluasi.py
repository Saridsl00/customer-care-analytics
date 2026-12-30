"""Membandingkan prediksi dengan label manual.

    python llm/evaluasi.py data/labels/golden_set.csv prediksi.csv
golden_set.csv: ticket_id, label    prediksi.csv: ticket_id, prediksi
"""
import sys

import pandas as pd

gold = pd.read_csv(sys.argv[1], dtype=str)
pred = pd.read_csv(sys.argv[2], dtype=str)
kosong = gold["label"].isna().sum()
if kosong:
    sys.exit(f"Masih ada {kosong} baris golden set tanpa label.")
if pred["ticket_id"].duplicated().any():
    sys.exit("Ada ticket_id ganda di file prediksi.")
df = gold.merge(pred[["ticket_id", "prediksi"]], on="ticket_id", how="left")
df["prediksi"] = df["prediksi"].fillna("(tidak ada)")  # prediksi yang hilang dihitung salah

rows = []
for k in sorted(df["label"].unique()):
    tp = ((df.label == k) & (df.prediksi == k)).sum()
    p, r = tp / max((df.prediksi == k).sum(), 1), tp / (df.label == k).sum()
    rows.append((k, (df.label == k).sum(), p, r, 2 * p * r / (p + r) if p + r else 0))
hasil = pd.DataFrame(rows, columns=["kategori", "n", "precision", "recall", "f1"])
print(hasil.round(3).to_string(index=False))
print(f"\nJumlah data: {len(df)}\nAkurasi    : {(df.label == df.prediksi).mean():.3f}\nMacro-F1   : {hasil.f1.mean():.3f}")
print("\nConfusion matrix (baris = label asli)")
print(pd.crosstab(df.label, df.prediksi).to_string())
