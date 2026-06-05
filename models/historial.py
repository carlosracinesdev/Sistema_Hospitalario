from extensions import db
from datetime import datetime


class Historial(db.Model):

    __tablename__ = "historial_clinico"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    paciente_id = db.Column(
        db.Integer,
        db.ForeignKey("pacientes.id"),
        nullable=False
    )

    medico_id = db.Column(
        db.Integer,
        db.ForeignKey("medicos.id"),
        nullable=False
    )

    diagnostico = db.Column(
        db.Text,
        nullable=False
    )

    tratamiento = db.Column(
        db.Text
    )

    observaciones = db.Column(
        db.Text
    )

    fecha = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    paciente = db.relationship(
        "Paciente",
        backref="historiales"
    )

    medico = db.relationship(
        "Medico",
        backref="historiales"
    )