
CREATE VIEW vendas(ean, cat, 
    ano, trimestre, mes, dia_mes, dia_semana, 
    distrito, concelho, unidades)
AS
    SELECT P.ean, C.cat, EXTRACT(YEAR FROM TIMESTAMP E.instante), EXTRACT(QUARTER FROM TIMESTAMP E.instante),
        EXTRACT(MONTH FROM TIMESTAMP E.instante), EXTRACT(DAY FROM TIMESTAMP E.instante), EXTRACT(DOW FROM TIMESTAMP E.instante),
        R.distrito, R.concelho, E.unidades
    /*FROM produto P, categoria C, ponto_de_retalho R, evento_reposicao E*/
    FROM produto P INNER JOIN categoria C ON P.cat = C.nome
        AND produto P INNER JOIN evento_reposicao E ON P.ean = E.ean 
        AND ponto_de_retalho R;