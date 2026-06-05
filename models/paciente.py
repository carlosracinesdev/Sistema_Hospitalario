from extensions import db
from datetime import datetime

class Paciente(db.Model):

    __tablename__ = "pacientes"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey("usuarios.id"),
        unique=True
    )

    documento = db.Column(
        db.String(20),
        unique=True,
        nullable=False
    )

    nombres = db.Column(
        db.String(100),
        nullable=False
    )

    apellidos = db.Column(
        db.String(100),
        nullable=False
    )

    telefono = db.Column(
        db.String(20)
    )

    direccion = db.Column(
        db.String(200)
    )

    correo = db.Column(
        db.String(100)
    )

    fecha_nacimiento = db.Column(
        db.Date
    )

    fecha_registro = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    citas = db.relationship(
        "Cita",
        backref="paciente",
        lazy=True
    )