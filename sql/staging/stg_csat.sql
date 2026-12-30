-- CONTOH. Satu baris per tiket: ambil jawaban survei terakhir yang valid.
-- Masalah di data mentah: skor 0 (di luar skala 1-5) dan satu tiket bisa punya lebih dari satu jawaban.
WITH typed AS (
    SELECT
        ticket_id,
        CAST(score AS INTEGER)          AS csat_score,
        CAST(submitted_at AS TIMESTAMP) AS submitted_at
    FROM raw_csat
)
SELECT *
FROM typed
WHERE csat_score BETWEEN 1 AND 5
QUALIFY row_number() OVER (PARTITION BY ticket_id ORDER BY submitted_at DESC) = 1
