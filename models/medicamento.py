from extensions import db

class Medicamento(db.Model):

    __tablename__ = "medicamentos"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    descripcion = db.Column(
        db.Text
    )

    stock = db.Column(
        db.Integer,
        default=0
    )

    fecha_vencimiento = db.Column(
        db.Date
    )