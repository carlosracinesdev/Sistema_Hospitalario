from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required

from extensions import db
from models.historial import Historial
from models.paciente import Paciente
from models.medico import Medico

# El prefijo de URL es /historial
historial_bp = Blueprint(
    "historial",
    __name__,
    url_prefix="/historial"
)

# SE CORRIGIÓ AQUÍ: Doble ruta para capturar tanto "/historial" como "/historial/"
@historial_bp.route("")
@historial_bp.route("/")
@login_required
def listar():
    historiales = Historial.query.order_by(
        Historial.fecha.desc()
    ).all()

    return render_template(
        "historial/listar.html",
        historiales=historiales
    )

@historial_bp.route("/crear", methods=["GET", "POST"])
@login_required
def crear():
    pacientes = Paciente.query.all()
    medicos = Medico.query.all()

    if request.method == "POST":
        historial = Historial(
            paciente_id=request.form["paciente_id"],
            medico_id=request.form["medico_id"],
            diagnostico=request.form["diagnostico"],
            tratamiento=request.form["tratamiento"],
            observaciones=request.form["observaciones"]
        )

        db.session.add(historial)
        db.session.commit()

        flash("Historial clínico registrado con éxito")

        # SE CORRIGIÓ AQUÍ: Apunta de forma limpia al blueprint y su función
        return redirect(
            url_for("historial.listar")
        )

    return render_template(
        "historial/crear.html",
        pacientes=pacientes,
        medicos=medicos
    )