from flask import request, render_template, redirect, url_for, Blueprint, flash
from flask_login import login_user, logout_user, login_required, current_user
from blueprintapp.core.forms import LoginForm, RegistrationForm
from blueprintapp.miembros.models import Miembro
from blueprintapp.app import db

bp_core = Blueprint('bp_core', __name__, template_folder='templates')

@bp_core.route("/")
def index():
    return render_template('core/index.html')

@bp_core.route("/login", methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('bp_core.index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = Miembro.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            flash(f'¡Bienvenido {user.nombre}!', 'success')
            return redirect(url_for('bp_core.index'))
        else:
            flash('Email o contraseña incorrectos', 'danger')
    
    return render_template('core/login.html', form=form)

@bp_core.route("/register", methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('bp_core.index'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        user = Miembro(
            nombre=form.nombre.data,
            email=form.email.data
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('¡Registro exitoso! Ahora puedes iniciar sesión', 'success')
        return redirect(url_for('bp_core.login'))
    
    return render_template('core/register.html', form=form)

@bp_core.route("/logout")
@login_required
def logout():
    logout_user()
    flash('Has cerrado sesión correctamente', 'info')
    return redirect(url_for('bp_core.login'))

@bp_core.route("/profile")
@login_required
def profile():
    return render_template('core/profile.html', user=current_user)