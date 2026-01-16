drop trigger if exists check_category_loop on tem_outra;
drop trigger if exists chk_product_replenishment_trigger on evento_reposicao;
drop trigger if exists chk_product_replenishment_shelve_trigger on evento_reposicao;

/*--------------- ri-1 -----------*/
create or replace function check_category_loop()
returns trigger as
$$
begin
    if (select exists(select 1 from tem_outra where tem_outra.categoria = new.super_categoria
    and tem_outra.super_categoria = new.categoria)) then
        raise exception 'categoria contida em si prã³pria';
    else
        return new;
    end if;
end;
$$ language plpgsql;

create trigger check_category_loop
before update or insert on tem_outra
for each row execute procedure check_category_loop();

/*--------------- ri-4 -----------*/
create or replace function check_product_replenishment()
returns trigger as
$$
begin
    if(select ean
        from planograma
        where ean = new.ean
        and new.fabricante=planograma.fabricante
        and new.num_serie=planograma.num_serie
        and new.nro=planograma.nro
        and planograma.unidades >= new.unidades) is not null then
        return new;
    else
        raise exception 'numero de unidades excede unidades do planograma';
    end if;
end;
$$ language plpgsql;

create trigger chk_product_replenishment_trigger
before update or insert on evento_reposicao
for each row execute procedure check_product_replenishment();

/*--------------- ri-5 -----------*/
create or replace function check_product_replenishment_shelve()
returns trigger as
$$
begin
    if(select prateleira.nro
       from prateleira, tem_categoria
       where new.ean = tem_categoria.ean
       and new.num_serie = prateleira.num_serie
       and new.fabricante = prateleira.fabricante
       and new.nro = prateleira.nro
       and tem_categoria.nome = prateleira.nome
        ) is not null then
        return new;
    else
        raise exception 'produto a ser reposto em prateleira errada';
    end if;
end;
$$ language plpgsql;

create trigger chk_product_replenishment_shelve_trigger
before update or insert on evento_reposicao
for each row execute procedure check_product_replenishment_shelve();
