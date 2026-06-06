from blueprintapp.app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class Miembro(UserMixin, db.Model):
    __tablename__ = "miembros"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    password_hash = db.Column(db.String(128), nullable=True)

    def set_password(self, password):
        """Hashea y guarda la contraseña"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verifica la contraseña"""
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<MIEMBRO: {self.nombre} - {self.email}>"