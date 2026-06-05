from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required

from extensions import db
from models.paciente import Paciente
from utils.permisos import solo_admin

pacientes_bp = Blueprint(
    "pacientes",
    __name__,
    url_prefix="/pacientes"
)

@pacientes_bp.route("/")
@login_required
def listar():

    pacientes = Paciente.query.all()

    return render_template(
        "pacientes/listar.html",
        pacientes=pacientes
    )


@pacientes_bp.route("/crear", methods=["GET", "POST"])
@login_required
def crear():

    solo_admin()

    if request.method == "POST":

        paciente = Paciente(
            documento=request.form["documento"],
            nombres=request.form["nombres"],
            apellidos=request.form["apellidos"],
            telefono=request.form["telefono"],
            direccion=request.form["direccion"],
            correo=request.form["correo"]
        )

        db.session.add(paciente)
        db.session.commit()

        flash("Paciente registrado")

        return redirect(
            url_for("pacientes.listar")
        )

    return render_template(
        "pacientes/crear.html"
    )


@pacientes_bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):

    solo_admin()

    paciente = Paciente.query.get_or_404(id)

    if request.method == "POST":

        paciente.documento = request.form["documento"]
        paciente.nombres = request.form["nombres"]
        paciente.apellidos = request.form["apellidos"]
        paciente.telefono = request.form["telefono"]
        paciente.direccion = request.form["direccion"]
        paciente.correo = request.form["correo"]

        db.session.commit()

        flash("Paciente actualizado")

        return redirect(
            url_for("pacientes.listar")
        )

    return render_template(
        "pacientes/editar.html",
        paciente=paciente
    )


@pacientes_bp.route("/eliminar/<int:id>")
@login_required
def eliminar(id):

    solo_admin()

    paciente = Paciente.query.get_or_404(id)

    db.session.delete(paciente)
    db.session.commit()

    flash("Paciente eliminado")

    return redirect(
        url_for("pacientes.listar")
    )