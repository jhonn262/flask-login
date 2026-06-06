from blueprintapp.app import create_app, db
from blueprintapp.miembros.models import Miembro
from blueprintapp.tareas.models import Tarea

app = create_app()

with app.app_context():
    # Eliminar todas las tablas existentes
    db.drop_all()
    print("🗑️ Tablas eliminadas")
    
    # Crear todas las tablas nuevamente
    db.create_all()
    print("✅ Tablas creadas:")
    print("   - miembros")
    print("   - tareas")
    
    print("\n📌 Base de datos lista para usar!")