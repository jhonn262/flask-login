from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager  # <-- Agregar esta importación

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()  # <-- Agregar esta línea

def create_app():
    app = Flask(__name__, template_folder='templates')
    
    # Configuración secreta (necesaria para sesiones)
    app.config['SECRET_KEY'] = 'tu-clave-secreta-cambiala-por-algo-seguro'  # <-- Agregar
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_equipo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)  # <-- Agregar esta línea
    
    # Configurar la vista de login
    login_manager.login_view = 'bp_core.login'  # <-- Agregar esta línea
    login_manager.login_message = 'Por favor inicia sesión para acceder a esta página'  # <-- Opcional

    # 1. Importación del blueprint (Para cada modulo)
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.core.routes import bp_core
    from blueprintapp.tareas.routes import bp_tarea

    # 2. Registrar el blueprint (Para cada modulo)
    app.register_blueprint(bp_miembro, url_prefix="/miembros")
    app.register_blueprint(bp_core, url_prefix="/")
    app.register_blueprint(bp_tarea, url_prefix="/tareas")

    return app

# Esto va DESPUÉS de create_app, al final del archivo
@login_manager.user_loader
def load_user(user_id):
    from blueprintapp.miembros.models import Miembro
    return Miembro.query.get(int(user_id))