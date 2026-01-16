from datetime import datetime
import random
import hashlib
from pydantic import BaseModel

n = 10000
serial_number = 'serial_number'
manuf = 'manuf'
nro = 'nro'
tin = 'tin'
nome = 'nome'
ean = 'ean'


def generate_random_int(num_samples : int):
    return random.sample(range(1, n), num_samples)


def generate_random_string(num_strings : int):
    return [f'{hashlib.md5(i)}' for i in generate_random_int(num_strings)]


def generate_num_string(seed:str, num_strs: int):
    return [(seed + f'{i}') for i in generate_random_int(num_strs)]


def random_times(start, end, n):
    frmt = '%d-%m-%Y %H:%M:%S'
    stime = datetime.strptime(start, frmt)
    etime = datetime.strptime(end, frmt)
    td = etime - stime
    return [random.random() * td + stime for _ in range(n)]


class DBVars(BaseModel):
    cat_name = generate_num_string("Cat_", 100)
    prod_name = generate_num_string("Prod_", 100)
    ean = generate_random_int(100)
    descr = generate_num_string("Desc_", 100)
    ivm = generate_num_string("Cat_", 100)
    serial_number = generate_random_int(100)
    manuf = generate_num_string("Manuf_", 100)
    ret_point_name = generate_num_string("RetailerPoint_", 100)
    district = generate_num_string("District_", 100)
    council = generate_num_string("Council_", 100)
    loc = generate_num_string("Loc_", 100)
    nro = generate_random_int(100)
    height = generate_random_int(100)
    faces = generate_random_int(100)
    units = generate_random_int(100)
    tin = generate_random_int(100)
    ret_name = generate_num_string("Retailer_", 100)
    instant = random_times("01-01-2001 00:00:00", "01-01-2023 00:00:00", 100)


def insert(table: str, columns: list[str], values: list[list]):
    # format cols
    if len(columns) != len(values):
        raise Exception('Columns and values lengths must be equal')

    col_str = f''

    for i in range(len(columns)):
        col_str += columns[i]
        if len(columns) < len(columns)-1:
            col_str += ', '

    col_str = ', '.join(columns)
    min_len = min([len(i) for i in values])

    lines = []
    for i in range(min_len):
        line = []
        for value in values:
            if not isinstance(value[i], int):
                line.append(f'\'{value[i].__str__()}\'')
            else:
                line.append(f'{value[i].__str__()}')
        lines.append(', '.join(line))

    return ";\n".join([f'insert into {table} ({col_str}) values ({line})' for line in lines])+";\n"


def add_insert(insert_list: list, table: str, columns: list[str], values: list[list]):
    insert_list.append(insert(table, columns, values))
    return


def main():
    db = DBVars()
    inserts = []
    add_insert(inserts, 'categoria', [nome], [db.cat_name])
    add_insert(inserts, 'categoria_simples', [nome], [db.cat_name])
    add_insert(inserts, 'produto', [ean, 'descr', 'cat'], [db.ean, db.descr, db.cat_name])
    add_insert(inserts, 'tem_categoria', [ean, nome], [db.ean, db.cat_name])
    add_insert(inserts, 'ivm', [serial_number, manuf], [db.serial_number, db.manuf])
    add_insert(inserts, 'ponto_de_retalho', [nome, 'distrito', 'concelho'], [db.ret_point_name, db.district, db.council])
    add_insert(inserts, 'instalada_em', [serial_number, manuf, 'localizacao'],
               [db.serial_number, db.manuf, db.serial_number])
    add_insert(inserts, 'prateleira', [nro, serial_number, manuf, nome, 'height'],
               [db.nro, db.serial_number, db.manuf, db.cat_name, db.height])
    add_insert(inserts, 'planogram', [ean, serial_number, manuf, nro, 'faces', 'units', 'loc'],
               [db.ean, db.serial_number, db.manuf, db.nro, db.faces, db.units, db.loc])
    add_insert(inserts, 'retailer', [tin, nome], [db.tin, db.ret_name])
    add_insert(inserts, 'responsavel_por', [tin, 'nome_cat', serial_number, manuf],
               [db.tin, db.cat_name, db.serial_number, db.manuf])
    add_insert(
        inserts,
        'replenishment_event',
        [ean, serial_number, manuf, nro, 'units', tin, 'instant'],
        [db.ean, db.serial_number, db.manuf, db.nro, db.units, db.tin, db.instant]
    )

    with open('inserts3.sql', "w") as file:
        file.truncate(0)
        file.write('\n'.join(inserts))
    print('\n'.join(inserts))
    return


if __name__ == "__main__":
    main()
