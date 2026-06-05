from extensions import db
from datetime import datetime

class Notificacion(db.Model):

    __tablename__ = "notificaciones"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey("usuarios.id")
    )

    titulo = db.Column(
        db.String(200),
        nullable=False
    )

    mensaje = db.Column(
        db.Text,
        nullable=False
    )

    leida = db.Column(
        db.Boolean,
        default=False
    )

    fecha = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )