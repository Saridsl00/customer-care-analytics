-- Tahap 1: Mengubah tipe data pesanan
WITH pesanan AS (
    SELECT
        order_id,
        customer_id,

        CAST(order_ts AS TIMESTAMP) AS order_ts,

        CAST(order_value_idr AS BIGINT)
            AS order_value_idr,

        courier,

        CAST(promised_date AS DATE)
            AS promised_date,

        CAST(delivered_date AS DATE)
            AS delivered_date,

        status

    FROM raw_orders
)

-- Tahap 2: Menentukan keterlambatan pengiriman
SELECT
    *,
    CASE
        WHEN status = 'selesai'
        THEN delivered_date > promised_date
        ELSE NULL
    END AS is_late

FROM pesanan;