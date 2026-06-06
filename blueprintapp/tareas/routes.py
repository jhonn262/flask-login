# Librerías a usar en el modulo
from flask import request, render_template, redirect, url_for, Blueprint, flash
from flask_login import login_required, current_user

# Referencia a la base de datos
from blueprintapp.app import db

# Modelos con los que interactuaría el modulo
from blueprintapp.tareas.models import Tarea

bp_tarea = Blueprint('bp_tarea', __name__, template_folder='templates')

@bp_tarea.route("/")
@login_required
def index():
    tareas = Tarea.query.all()
    return render_template('tareas/index.html', tareas=tareas)

@bp_tarea.route("/create", methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'GET':
        return render_template('tareas/create.html')
    elif request.method == 'POST':
        description = request.form.get('description')
        completado = True if 'completado' in request.form else False
        # Crear un objeto tarea
        tarea = Tarea(description=description, completado=completado)
        # Insertar en la bd a través del ORM
        db.session.add(tarea)
        db.session.commit()
        flash('Tarea creada exitosamente', 'success')
        # Redireccion al listado de tareas
        return redirect(url_for('bp_tarea.index'))
