from extensions import db

class Medico(db.Model):

    __tablename__ = "medicos"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombres = db.Column(
        db.String(100),
        nullable=False
    )

    apellidos = db.Column(
        db.String(100),
        nullable=False
    )

    especialidad_id = db.Column(
        db.Integer,
        db.ForeignKey(
            "especialidades.id"
        )
    )

    telefono = db.Column(
        db.String(20)
    )

    correo = db.Column(
        db.String(100)
    )

    citas = db.relationship(
        "Cita",
        backref="medico",
        lazy=True
    )