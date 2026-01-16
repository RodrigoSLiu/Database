DROP TABLE IF EXISTS categoria, categoria_simples, super_categoria, tem_outra, produto, tem_categoria, ivm, ponto_de_retalho, instalada_em, prateleira, planogram, retailer, responsavel_por, replenishment_event;
CREATE TABLE IF NOT EXISTS categoria  (
	nome varchar primary key
);

CREATE TABLE IF NOT EXISTS categoria_simples  (
	nome varchar primary key,
	CONSTRAINT fk_nome FOREIGN KEY(nome) REFERENCES categoria
);

CREATE TABLE IF NOT EXISTS super_categoria  (
	nome varchar primary key,
	CONSTRAINT fk_nome FOREIGN KEY(nome) REFERENCES categoria
);

CREATE TABLE IF NOT EXISTS tem_outra  (
	super_categoria varchar not null,
    categoria varchar UNIQUE,
    CONSTRAINT fk_categoria FOREIGN KEY(categoria) REFERENCES categoria,
	CONSTRAINT fk_super_categoria FOREIGN KEY(super_categoria) REFERENCES super_categoria
);

CREATE TABLE IF NOT EXISTS produto (
	ean integer primary key UNIQUE,
	descr varchar not null,
	cat varchar,
	CONSTRAINT fk_cat FOREIGN KEY(cat) REFERENCES categoria
);

CREATE TABLE IF NOT EXISTS tem_categoria (
	ean integer primary key UNIQUE,
	nome varchar,
	CONSTRAINT fk_nome FOREIGN KEY(nome) REFERENCES categoria,
	CONSTRAINT fk_ean FOREIGN KEY(ean) REFERENCES produto
);

CREATE TABLE IF NOT EXISTS ivm (
	serial_number int UNIQUE,
	manuf varchar,
	PRIMARY KEY (serial_number, manuf)
);



CREATE TABLE IF NOT EXISTS ponto_de_retalho  (
	nome varchar primary key UNIQUE,
	distrito varchar, 	
	concelho varchar 
);

CREATE TABLE IF NOT EXISTS instalada_em  (
	serial_number integer,
	manuf varchar,
	localizacao varchar, --
	CONSTRAINT fk_serial FOREIGN KEY(serial_number, manuf) REFERENCES ivm(serial_number, manuf)
);

CREATE TABLE IF NOT EXISTS prateleira (
	nro integer UNIQUE,
	serial_number int,
	manuf varchar,
	nome varchar,
	height integer,
	PRIMARY KEY (nro, serial_number),
	CONSTRAINT fk_nome FOREIGN KEY(nome) REFERENCES categoria(nome),
	CONSTRAINT fk_serial FOREIGN KEY(serial_number, manuf) REFERENCES ivm(serial_number, manuf)
	
);

CREATE TABLE IF NOT EXISTS planogram  (
	---(ean, serial_number, nr, faces, units, loc)
	ean int,
	serial_number int,
	manuf varchar,
	nro int,
	faces int, 
	units int,
	loc varchar,
	CONSTRAINT fk_ean FOREIGN KEY(ean) REFERENCES produto(ean),
	CONSTRAINT fk_sn  FOREIGN KEY(serial_number, manuf) REFERENCES ivm(serial_number, manuf),
	CONSTRAINT fk_nro  FOREIGN KEY(nro) REFERENCES prateleira(nro)
);

CREATE TABLE IF NOT EXISTS retailer  (
	tin integer primary key,
	nome varchar UNIQUE 	
);

CREATE TABLE IF NOT EXISTS responsavel_por (
	tin integer,
	nome_cat varchar,
	serial_number int,
	manuf varchar, 	
	CONSTRAINT fk_tin  FOREIGN KEY(tin) REFERENCES retailer(tin),
	CONSTRAINT fk_sn  FOREIGN KEY(serial_number, manuf) REFERENCES ivm(serial_number, manuf)
);


CREATE TABLE IF NOT EXISTS replenishment_event  (
	ean int,
	serial_number int,
	manuf varchar,
	nro int,
	units int,
	tin int,
	instant timestamp UNIQUE,
	primary key (instant),
	CONSTRAINT fk_sn  FOREIGN KEY(serial_number) REFERENCES ivm(serial_number),
	CONSTRAINT fk_nro  FOREIGN KEY(nro) REFERENCES prateleira(nro),
	CONSTRAINT fk_tin FOREIGN KEY(tin) REFERENCES retailer(tin)
);