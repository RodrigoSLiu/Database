#!/usr/bin/python3
from wsgiref.handlers import CGIHandler
from flask import Flask
from flask import render_template, request, redirect, url_for
import psycopg2
import psycopg2.extras


## SGBD configs
DB_HOST = "db.tecnico.ulisboa.pt"
DB_USER = "ist196909"
DB_DATABASE = DB_USER
DB_PASSWORD = "kvux4640"
DB_CONNECTION_STRING = "host=%s dbname=%s user=%s password=%s" % (
    DB_HOST,
    DB_DATABASE,
    DB_USER,
    DB_PASSWORD,
)

app = Flask(__name__)

#############
# MAIN MENU #
#############
@app.route("/")
def index():
    try:
        return render_template("index.html", params=request.args)
    except Exception as e:
        return str(e)

@app.route("/menu")
def menu():
    try:
        return render_template("index.html", params=request.args)
    except Exception as e:
        return str(e)

##############
# Categorias #
##############

@app.route("/categorias", methods=["GET"])
def editar_categorias():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT c.nome FROM categoria AS c;"
        cursor.execute(query)
        return render_template("categorias.html", cursor=cursor, params=request.args)
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close()

@app.route("/categorias/insert")
def insert_categoria():
    try:
        return render_template("insert_categoria.html", params=request.args)
    except Exception as e:
        return str(e)
    
@app.route("/categorias/insert/execute", methods=["POST"])
def execute_insert_super():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "INSERT INTO categoria (nome) VALUES (%s);"
        data = (request.form["nome"],)
        cursor.execute(query, data)
        query = "INSERT INTO categoria_simples (nome) VALUES (%s);"
        cursor.execute(query, data)
        dbConn.commit()
        return redirect(url_for("editar_categorias"))
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close()

@app.route("/categorias/delete")
def delete_super():
    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT * FROM categoria_simples;"
        cursor.execute(query)
        simples = cursor.fetchall()
        query = "SELECT * FROM super_categoria;"
        cursor.execute(query)
        super = cursor.fetchall()

        return render_template("delete_categoria.html", simples=simples, super=super, params=request.args)
    except Exception as e:
        return str(e)

@app.route("/categorias/delete/execute", methods=["POST"])
def execute_delete_categoria():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        simples = request.form.get("simples")
        super = request.form.get("super")
        is_super = request.form.get("isSuper")

        if (simples != None and is_super != "1"):
            query = "DELETE FROM tem_outra WHERE categoria=(%s);"
            data = (request.form["simples"],)
            cursor.execute(query, data)

            query = "DELETE FROM categoria_simples WHERE nome=(%s);"
            cursor.execute(query, data)

            query = "DELETE FROM categoria WHERE nome=(%s);"
            cursor.execute(query, data)

        elif (super != None and is_super == "1"):
            query = "DELETE FROM tem_outra WHERE super_categoria=(%s);"
            data = (request.form["super"],)
            cursor.execute(query, data)
            
            query = "DELETE FROM super_categoria WHERE nome=(%s);"
            cursor.execute(query, data)

            query = "DELETE FROM categoria WHERE nome=(%s);"
            cursor.execute(query, data)

        dbConn.commit()
        return redirect(url_for("editar_categorias"))
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close()

@app.route("/categorias/sub_categorias/insert")
def insert_sub_categoria():
    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT * FROM categoria_simples;"
        cursor.execute(query)
        simples = cursor.fetchall()
        return render_template("insert_has_other.html", simples=simples, params=request.args)
    except Exception as e:
        return str(e)

@app.route("/categorias/sub_categorias/insert/execute", methods=["POST"])
def execute_insert_sub_categoria():
    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "INSERT INTO super_categoria (nome) VALUES (%s) ON CONFLICT DO NOTHING;"
        data = (request.form.get("super"),)
        cursor.execute(query, data)
        query = "DELETE FROM categoria_simples WHERE nome=(%s);"
        data = (request.form.get("super"),)
        cursor.execute(query, data)
        query = "INSERT INTO tem_outra (super_categoria, categoria) VALUES (%s, %s);"
        data = (request.form.get("super"), request.form.get("simples"))
        cursor.execute(query, data)
        dbConn.commit()
        return redirect(url_for("editar_sub_categoria"))
    except Exception as e:
        return str(e) 

#############
# Retailers #
#############

@app.route("/retailers", methods=["GET"])
def editar_retailer():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT * FROM retailer AS r NATURAL JOIN responsavel_por;"
        cursor.execute(query)
        return render_template("retailers.html", cursor=cursor, params=request.args)
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close()

@app.route("/retailers/insert")
def insert_retalhista():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT c.nome FROM categoria AS c;"
        cursor.execute(query)
        categoria = cursor.fetchall()
        query = "SELECT i.serial_number, i.manuf FROM ivm AS i;"
        cursor.execute(query)
        ivm = cursor.fetchall()

        return render_template("insert_retailer.html", categoria=categoria, ivm=ivm, params=request.args)
    except Exception as e:
        return str(e)
    
@app.route("/retailers/insert/execute", methods=["POST"])
def execute_insert_retailer():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "INSERT INTO retailer (tin, nome) VALUES (%s, %s);"
        data = (request.form["tin"] , request.form["nome"])
        cursor.execute(query, data)
        query = "INSERT INTO responsavel_por (tin, nome_cat, serial_number, manuf) VALUES (%s, %s, %s, %s);"
        data = (request.form["tin"], request.form["categoria"], request.form["ivm"].split(',')[0], request.form["ivm"].split(',')[1].strip())
        cursor.execute(query, data)
        dbConn.commit()
        return redirect(url_for("editar_retailer"))
    except Exception as e:
        dbConn.rollback()
        return str(e)
    finally:
        dbConn.commit()
        cursor.close()
        dbConn.close()

@app.route("/retailers/delete")
def delete_retailer():
    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT * FROM retailer;"
        cursor.execute(query)
        retailer = cursor.fetchall()
        return render_template("delete_retailer.html", retailer=retailer, params=request.args)
    except Exception as e:
        return str(e)

@app.route("/retailers/delete/execute", methods=["POST"])
def execute_delete_retailer():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "DELETE FROM replenishment_event WHERE tin=(%s);"
        data = (request.form.get("retailer").strip("(").strip(")").split(",")[0],)
        cursor.execute(query, data)
        query = "DELETE FROM responsavel_por WHERE tin=(%s);"
        cursor.execute(query, data)
        query = "DELETE FROM retailer WHERE tin=(%s);"
        cursor.execute(query, data)
        dbConn.commit()
        return redirect(url_for("editar_retailer"))
    except Exception as e:
        dbConn.rollback()
        return str(e)
    finally:
        dbConn.commit()
        cursor.close()
        dbConn.close()

##################
# IVM reposicoes #
##################

@app.route("/list_ivm", methods=["GET"])
def editar_ivm_repo():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT * FROM ivm;"
        cursor.execute(query)
        return render_template("ivm.html", cursor=cursor, params=request.args)
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close()

@app.route("/list_ivm/list", methods=["GET"])
def list_ivm_repo():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT * FROM ivm;"
        cursor.execute(query)
        ivm = cursor.fetchall()
        return render_template("ivm_event.html", ivm=ivm, params=request.args)
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close()

@app.route("/list_ivm/list/execute", methods=["POST"])
def execute_list_ivm():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT t.nome, SUM(r.units) FROM replenishment_event AS r \
            INNER JOIN tem_categoria AS t ON r.ean=t.ean \
            WHERE serial_number=%s AND manuf=%s \
            GROUP BY t.nome;"
        data = request.form.get("evento").strip("(").strip(")").split(", ")
        data = (data[0], data[1].strip("'"))
        cursor.execute(query, data)
        return render_template("ivm_event_show.html", cursor=cursor, params=request.args)
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close()

##################
# Sub categorias #
##################

@app.route("/list_sub_categorias", methods=["GET"])
def editar_sub_categoria():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT t.super_categoria, t.categoria FROM tem_outra AS t;"
        cursor.execute(query)
        return render_template("has_other.html", cursor=cursor, params=request.args)
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close()

@app.route("/list_sub_categorias/list")
def list_sub_categoria():
    dbConn = None
    cursor = None

    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "SELECT s.nome FROM super_categoria AS s;"
        cursor.execute(query)
        super = cursor.fetchall()
        return render_template("search_has_other.html", super=super, cursor=cursor, params=request.args)
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close() 

@app.route("/list_sub_categorias/list/execute")
def execute_list_has_other():
    dbConn = None
    cursor = None
    try:
        dbConn = psycopg2.connect(DB_CONNECTION_STRING)
        cursor = dbConn.cursor(cursor_factory = psycopg2.extras.DictCursor)
        query = "WITH RECURSIVE generation AS (\
                    SELECT super_categoria,\
                        categoria,\
                        0 AS generation_number\
                    FROM tem_outra\
                    WHERE super_categoria=(%s)\
\
                    UNION ALL\
\
                    SELECT child.super_categoria,\
                        child.categoria,\
                        generation_number+1 AS generation_number\
                    FROM tem_outra AS child\
                    JOIN generation g\
                    ON g.categoria = child.super_categoria\
\
                )\
\
                    SELECT  g.super_categoria AS child_super_categoria,\
                            g.generation_number,\
                            parent.super_categoria AS parent_super_categoria\
                    FROM generation AS g\
                    JOIN tem_outra AS parent\
                    ON g.categoria = parent.super_categoria\
                    ORDER BY generation_number;"
        data = (request.args.get("super"),)
        cursor.execute(query, data)
        tree = cursor.fetchall()
        for i in range(len(tree)):
            tree[i].pop(1)
        
        query = "SELECT t.super_categoria, t.categoria FROM tem_outra AS t WHERE super_categoria=(%s)"
        data = (tree[-1][-1],)
        cursor.execute(query, data)
        last = cursor.fetchall()

        query = "SELECT t.super_categoria, t.categoria FROM tem_outra AS t WHERE super_categoria=(%s)"
        data = (request.args.get("super"),)
        cursor.execute(query, data)
        same_par = cursor.fetchall()
        
        final = [x for x in tree]
        final += [x for x in same_par if x not in final]
        if last[0] not in final:
            final += last

        return render_template("show_has_other.html", final=final, same_par=same_par, cursor=cursor, params=request.args)
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        dbConn.close()


CGIHandler().run(app)