--query 1
select rt.nome from retailer rt,
    (select rp.tin, rp.cnt from
        (
            select count(tin) as cnt, tin from responsavel_por group by tin
        ) rp,
        (
            select max(cnt) as mx from
                (
                    select count(tin) as cnt, tin from responsavel_por group by tin
                ) tin_freq
        ) mx
        where mx.mx = rp.cnt
        ) mx_tins
where mx_tins.tin = rt.tin;

--query 2
select rt.nome from super_categoria sc, responsavel_por rp, retailer rt where rp.nome_cat = sc.nome and rt.tin = rp.tin;

--query 3
select pr.ean from produto pr left join replenishment_event re on re.ean = pr.ean where re.ean is NULL;

--query 4
select ean from (select ean, tin from replenishment_event rp group by ean, tin) as gr_ean group by ean having count(*) = 1;
