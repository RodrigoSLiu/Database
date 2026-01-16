-- P1: para uma dada categoria, listar o ean e descrição dos produtos com mais de 10 reposições de uma determinada data
select p.ean, p.descr from product p, replenishment_event r, category c, has h  
where p.ean = r.ean and h.ean = p.ean and h.name_id = c.name_id and c.name_id = 'Barras Energéticas' and r.instant::date > '2021-12-31'
group by p.ean, c.name_id
having sum(r.units) > 10

-- P1 helper
select p.ean, p.descr,sum(r.units) from product p, replenishment_event r, category c, has h  
where p.ean = r.ean and h.ean = p.ean and h.name_id = c.name_id and c.name_id = 'Barras Energéticas' and r.instant::date > '2021-12-31'
group by p.ean, c.name_id
having sum(r.units) > 1

-- P2: para um produto EAN, listar os números de série das IVMs onde o produto pode ser apresentado
select i.serial_number from ivm i,planogram pl, shelve s
where i.serial_number = pl.serial_number and s.serial_number = pl.serial_number and pl.ean = '5'

-- P3: Para uma dada categoria (e.g., “Sopas Take-Away”), apresente o seu número de subcategorias 
--     considerando apenas os seus descendentes diretos;
select count(*) from category c, has_other h
where 
 c.name_id = 'Bebidas' and 
 c.name_id = h.super_name
--c.name_id = 'Sumos naturais' and 


-- P4: Indique o EAN e a designação do produto mais reposto.
select p.ean, p.descr,sum(r.units) s from product p, replenishment_event r 
where p.ean = r.ean 
group by p.ean
order by s desc
limit 1