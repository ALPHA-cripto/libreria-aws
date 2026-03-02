from flask import Flask, render_template, request, redirect
import mysql.connector
import os

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )

# 🔹 LISTAR LIBROS
@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM libros")
    libros = cursor.fetchall()
    return render_template("index.html", libros=libros)

# 🔹 FORMULARIO CREAR
@app.route("/crear")
def crear():
    return render_template("crear.html")

# 🔹 GUARDAR LIBRO
@app.route("/guardar", methods=["POST"])
def guardar():
    titulo = request.form["titulo"]
    autor = request.form["autor"]
    anio = request.form["anio"]
    genero = request.form["genero"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO libros (titulo, autor, anio, genero) VALUES (%s,%s,%s,%s)",
        (titulo, autor, anio, genero)
    )
    conn.commit()

    return redirect("/")

# 🔹 FORMULARIO EDITAR
@app.route("/editar/<int:id>")
def editar(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM libros WHERE id=%s", (id,))
    libro = cursor.fetchone()
    return render_template("editar.html", libro=libro)

# 🔹 ACTUALIZAR
@app.route("/actualizar/<int:id>", methods=["POST"])
def actualizar(id):
    titulo = request.form["titulo"]
    autor = request.form["autor"]
    anio = request.form["anio"]
    genero = request.form["genero"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE libros
        SET titulo=%s, autor=%s, anio=%s, genero=%s
        WHERE id=%s
    """, (titulo, autor, anio, genero, id))
    conn.commit()

    return redirect("/")

# 🔹 ELIMINAR
@app.route("/eliminar/<int:id>")
def eliminar(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM libros WHERE id=%s", (id,))
    conn.commit()

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)