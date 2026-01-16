insert into category (name_id) values ('Vegetais');
insert into category (name_id) values ('Congelados');
insert into category (name_id) values ('Barras Energéticas');
insert into category (name_id) values ('Bebidas');
insert into category (name_id) values ('Sumos naturais');
insert into category (name_id) values ('Sumos com gás');
insert into category (name_id) values ('Sumos sem gás');

insert into has_other (super_name, name_id) values ('Bebidas', 'Sumos naturais');
insert into has_other (super_name, name_id) values ('Bebidas', 'Sumos com gás');
insert into has_other (super_name, name_id) values ('Bebidas', 'Sumos sem gás');
insert into has_other (super_name, name_id) values ('Sumos naturais', 'Sumos sem gás');
    
insert into product (ean,descr) values ('1','Mars');
insert into product (ean,descr) values ('2','Cenouras');
insert into product (ean,descr) values ('3','Bróculos');
insert into product (ean,descr) values ('4','Castanhas congeladas');
insert into product (ean,descr) values ('5','Sagres');
insert into product (ean,descr) values ('6','Superbock');
insert into product (ean,descr) values ('7','Heineken');
insert into product (ean,descr) values ('8','Twix');
insert into product (ean,descr) values ('9','Lifebar');
insert into product (ean,descr) values ('10','Energize');

insert into retailer(tin,name_id) values (1,'Continente');
insert into retailer(tin,name_id) values (2,'Pingo Doce');
insert into retailer(tin,name_id) values (3,'Auchan');
insert into retailer(tin,name_id) values (4,'Lidl');


insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-22 10:10',2, '1');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-22 11:13',3, '1');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-01-22 11:14',4, '1');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-03-22 11:15',5, '1');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-22 11:17',1, '4');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-22 11:18',6, '1');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-22 11:19',7, '1');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-22 11:22',11, '2');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-22 11:23',8, '1');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-23 11:23',8, '9');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-24 11:23',4, '10');
insert into replenishment_event (tin,instant, units, ean)  values (1,'2022-02-25 11:23',2, '10');



insert into has (ean, name_id) values ('1','Barras Energéticas');
insert into has (ean, name_id) values ('8','Barras Energéticas');
insert into has (ean, name_id) values ('9','Barras Energéticas');
insert into has (ean, name_id) values ('10','Barras Energéticas');
insert into has (ean, name_id) values ('2','Vegetais');
insert into has (ean, name_id) values ('3','Vegetais');
insert into has (ean, name_id) values ('4','Congelados');
insert into has (ean, name_id) values ('5','Bebidas');
insert into has (ean, name_id) values ('6','Bebidas');
insert into has (ean, name_id) values ('7','Bebidas');

----------

insert into ivm (serial_number, manuf) values (1,'Avelino');
insert into ivm (serial_number, manuf) values (2,'Skynet');
insert into ivm (serial_number, manuf) values (3,'Tecnodyne');

insert into shelve (serial_number, nr, height, name_id) values (1, 1, 29, 'Barras Energéticas');
insert into shelve (serial_number, nr, height, name_id) values (2, 2, 39, 'Vegetais');
insert into shelve (serial_number, nr, height, name_id) values (3, 3, 49, 'Bebidas');
insert into shelve (serial_number, nr, height, name_id) values (3, 4, 59, 'Bebidas');

insert into planogram (ean, serial_number, nr) values ('1',1, 1);
insert into planogram (ean, serial_number, nr) values ('2',1, 2);
insert into planogram (ean, serial_number, nr) values ('3',1, 1);
insert into planogram (ean, serial_number, nr) values ('4',1, 1);
insert into planogram (ean, serial_number, nr) values ('5',2, 1);
insert into planogram (ean, serial_number, nr) values ('1',2, 1);