#Librerias a usar en el modulo
from flask import request, render_template, redirect, url_for, Blueprint, flash
from flask_login import login_required, current_user
from blueprintapp.app import db
from blueprintapp.miembros.models import Miembro

bp_miembro = Blueprint('bp_miembro', __name__, template_folder='templates')

@bp_miembro.route("/")
@login_required
def index():
    miembros = Miembro.query.all()
    return render_template('miembro/index.html', miembros=miembros)

@bp_miembro.route("/create", methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'GET':
        return render_template('miembro/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        
        # Crear un objeto miembro
        miembro = Miembro(nombre=nombre, email=email)
        
        # Insertar en la bd a traves del ORM
        db.session.add(miembro)
        db.session.commit()
        
        flash('Miembro creado exitosamente', 'success')
        # Redireccion al listado de miembros
        return redirect(url_for('bp_miembro.index'))