
/* 6.1 */

SELECT V.dia_semana, V.concelho, SUM(V.unidades) AS total_unidades
FROM vendas V
WHERE V.ano >= "2014" AND V.ano <= "2017"
GROUP BY CUBE(V.dia_semana, V.concelho)

/* 6.2 */

SELECT V.concelho, V.cat, V.dia_semana, SUM(V.unidades) AS total_unidades
FROM vendas v
WHERE v.distrito = "Lisboa"
GROUP BY CUBE(V.concelho, V.cat, V.dia_semana)