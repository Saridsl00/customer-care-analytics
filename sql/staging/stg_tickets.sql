-- Tahap 1: Menghapus duplikat dan tiket pengujian
WITH unik AS (
    SELECT DISTINCT *
    FROM raw_tickets
    WHERE customer_id NOT LIKE 'TEST%'
),

-- Tahap 2: Standardisasi channel dan zona waktu
wib AS (
    SELECT
        ticket_id,
        customer_id,
        order_id,

        -- Standardisasi channel
        CASE LOWER(TRIM(channel))
            WHEN 'wa' THEN 'whatsapp'
            WHEN 'live_chat' THEN 'chat'
            WHEN 'telepon' THEN 'phone'
            ELSE LOWER(TRIM(channel))
        END AS channel,

        -- Konversi waktu pembuatan tiket
        CASE
            WHEN ends_with(created_at, 'Z')
            THEN CAST(
                RTRIM(created_at, 'Z') AS TIMESTAMP
            ) + INTERVAL '7 hours'
            ELSE CAST(created_at AS TIMESTAMP)
        END AS created_at,

        -- Konversi waktu respons pertama
        CASE
            WHEN ends_with(first_response_at, 'Z')
            THEN CAST(
                RTRIM(first_response_at, 'Z') AS TIMESTAMP
            ) + INTERVAL '7 hours'
            ELSE CAST(first_response_at AS TIMESTAMP)
        END AS first_response_at,

        -- Konversi waktu penyelesaian
        CASE
            WHEN ends_with(resolved_at, 'Z')
            THEN CAST(
                RTRIM(resolved_at, 'Z') AS TIMESTAMP
            ) + INTERVAL '7 hours'
            ELSE CAST(resolved_at AS TIMESTAMP)
        END AS resolved_at,

        agent_id,
        handled_by,
        agent_category,

        -- Mengubah tipe data menjadi angka
        CAST(handle_time_sec AS INTEGER)
            AS handle_time_sec,

        first_message

    FROM unik
)

-- Tahap 3: Menangani anomali waktu
SELECT * REPLACE (
    CASE
        WHEN resolved_at < created_at
          OR resolved_at < first_response_at
        THEN NULL
        ELSE resolved_at
    END AS resolved_at
)
FROM wib;