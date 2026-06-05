from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required

from extensions import db
from models.medico import Medico
from models.especialidad import Especialidad
from utils.permisos import solo_admin

medicos_bp = Blueprint(
    "medicos",
    __name__,
    url_prefix="/medicos"
)

@medicos_bp.route("/")
@login_required
def listar():

    medicos = Medico.query.all()

    return render_template(
        "medicos/listar.html",
        medicos=medicos
    )


@medicos_bp.route("/crear", methods=["GET", "POST"])
@login_required
def crear():

    solo_admin()

    especialidades = Especialidad.query.all()

    if request.method == "POST":

        medico = Medico(
            nombres=request.form["nombres"],
            apellidos=request.form["apellidos"],
            especialidad_id=request.form["especialidad_id"],
            telefono=request.form["telefono"],
            correo=request.form["correo"]
        )

        db.session.add(medico)
        db.session.commit()

        flash("Médico registrado")

        return redirect(
            url_for("medicos.listar")
        )

    return render_template(
        "medicos/crear.html",
        especialidades=especialidades
    )


@medicos_bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):

    solo_admin()

    medico = Medico.query.get_or_404(id)
    especialidades = Especialidad.query.all()

    if request.method == "POST":

        medico.nombres = request.form["nombres"]
        medico.apellidos = request.form["apellidos"]
        medico.especialidad_id = request.form["especialidad_id"]
        medico.telefono = request.form["telefono"]
        medico.correo = request.form["correo"]

        db.session.commit()

        flash("Médico actualizado")

        return redirect(
            url_for("medicos.listar")
        )

    return render_template(
        "medicos/editar.html",
        medico=medico,
        especialidades=especialidades
    )


@medicos_bp.route("/eliminar/<int:id>")
@login_required
def eliminar(id):

    solo_admin()

    medico = Medico.query.get_or_404(id)

    db.session.delete(medico)
    db.session.commit()

    flash("Médico eliminado")

    return redirect(
        url_for("medicos.listar")
    )