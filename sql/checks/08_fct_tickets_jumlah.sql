-- butuh: fct_tickets, stg_tickets
-- JOIN tidak boleh menggandakan atau membuang tiket.
SELECT f.n, s.n FROM (SELECT count(*) n FROM fct_tickets) f, (SELECT count(*) n FROM stg_tickets) s WHERE f.n <> s.n
