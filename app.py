#CRUD completo crear, editar, eliminar, citas
from flask import Flask, request, render_template, redirect
import sqlite3

app = Flask(__name__)

def init_database():
    conn = sqlite3.connect("citas.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS pacientes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mascota TEXT NOT NULL,
            propietario TEXT NOT NULL,
            especie TEXT,
            fecha TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_database()

# READ - Agenda (ruta principal)
@app.route("/")
def index():
    conn = sqlite3.connect("citas.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pacientes")
    pacientes = cursor.fetchall()
    conn.close()
    return render_template('index.html', pacientes=pacientes)

# CREATE - Mostrar formulario
@app.route("/create")
def create():
    return render_template('create.html')

# CREATE - Guardar nueva cita
@app.route("/save", methods=['POST'])
def save():
    mascota     = request.form['mascota']
    propietario = request.form['propietario']
    especie     = request.form['especie']
    fecha       = request.form['fecha']

    conn = sqlite3.connect("citas.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO pacientes (mascota, propietario, especie, fecha)
        VALUES (?, ?, ?, ?)
    """, (mascota, propietario, especie, fecha))
    conn.commit()
    conn.close()
    return redirect("/")

# UPDATE - Mostrar formulario con datos
@app.route("/edit/<int:id>")
def paciente_edit(id):
    conn = sqlite3.connect("citas.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pacientes WHERE id = ?", (id,))
    paciente = cursor.fetchone()
    conn.close()
    return render_template("edit.html", paciente=paciente)

# UPDATE - Guardar cambios
@app.route("/update", methods=['POST'])
def paciente_update():
    id          = request.form['id']
    mascota     = request.form['mascota']
    propietario = request.form['propietario']
    especie     = request.form['especie']
    fecha       = request.form['fecha']

    conn = sqlite3.connect("citas.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE pacientes 
        SET mascota=?, propietario=?, especie=?, fecha=?
        WHERE id=?
    """, (mascota, propietario, especie, fecha, id))
    conn.commit()
    conn.close()
    return redirect("/")

# DELETE - Cancelar cita
@app.route("/delete/<int:id>")
def paciente_delete(id):
    conn = sqlite3.connect("citas.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM pacientes WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)