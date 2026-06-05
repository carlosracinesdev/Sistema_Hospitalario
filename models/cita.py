from extensions import db
from datetime import datetime

class Cita(db.Model):

    __tablename__ = "citas"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    paciente_id = db.Column(
        db.Integer,
        db.ForeignKey("pacientes.id")
    )

    medico_id = db.Column(
        db.Integer,
        db.ForeignKey("medicos.id")
    )

    fecha = db.Column(
        db.Date,
        nullable=False
    )

    hora = db.Column(
        db.Time,
        nullable=False
    )

    motivo = db.Column(
        db.Text
    )

    estado = db.Column(
        db.String(20),
        default="Pendiente"
    )

    fecha_creacion = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )