-- butuh: mart_daily_kpi, fct_tickets
-- Total di mart harus sama dengan total di fact table.
SELECT m.n, f.n, m.c, f.c
FROM (SELECT sum(tickets) n, sum(cost_idr) c FROM mart_daily_kpi) m, (SELECT count(*) n, sum(cost_idr) c FROM fct_tickets) f
WHERE m.n <> f.n OR abs(m.c - f.c) > 1
