from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from extensions import db
from models.cita import Cita
from models.paciente import Paciente
from models.medico import Medico

from datetime import datetime
from utils.permisos import solo_admin

citas_bp = Blueprint(
    "citas",
    __name__,
    url_prefix="/citas"
)

# LISTAR CITAS

@citas_bp.route("/")
@login_required
def listar():

    if current_user.rol_id == 1:

        citas = Cita.query.all()

    else:

        paciente = Paciente.query.filter_by(
            usuario_id=current_user.id
        ).first()

        if paciente:
            citas = Cita.query.filter_by(
                paciente_id=paciente.id
            ).all()
        else:
            citas = []

    return render_template(
        "citas/listar.html",
        citas=citas
    )


# CREAR CITA

@citas_bp.route("/crear", methods=["GET", "POST"])
@login_required
def crear():

    medicos = Medico.query.all()

    if current_user.rol_id == 1:

        pacientes = Paciente.query.all()

    else:

        paciente = Paciente.query.filter_by(
            usuario_id=current_user.id
        ).first()

        pacientes = [paciente] if paciente else []

    if request.method == "POST":

        fecha = datetime.strptime(
            request.form["fecha"],
            "%Y-%m-%d"
        ).date()

        hora = datetime.strptime(
            request.form["hora"],
            "%H:%M"
        ).time()

        nueva_cita = Cita(
            paciente_id=request.form["paciente_id"],
            medico_id=request.form["medico_id"],
            fecha=fecha,
            hora=hora,
            motivo=request.form["motivo"],
            estado="Pendiente"
        )

        db.session.add(nueva_cita)
        db.session.commit()

        flash("Cita registrada correctamente")

        return redirect(
            url_for("citas.listar")
        )

    return render_template(
        "citas/crear.html",
        pacientes=pacientes,
        medicos=medicos
    )


# EDITAR CITA

@citas_bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):

    solo_admin()

    cita = Cita.query.get_or_404(id)

    pacientes = Paciente.query.all()
    medicos = Medico.query.all()

    if request.method == "POST":

        cita.paciente_id = request.form["paciente_id"]
        cita.medico_id = request.form["medico_id"]

        cita.fecha = datetime.strptime(
            request.form["fecha"],
            "%Y-%m-%d"
        ).date()

        cita.hora = datetime.strptime(
            request.form["hora"],
            "%H:%M"
        ).time()

        cita.motivo = request.form["motivo"]

        db.session.commit()

        flash("Cita actualizada")

        return redirect(
            url_for("citas.listar")
        )

    return render_template(
        "citas/editar.html",
        cita=cita,
        pacientes=pacientes,
        medicos=medicos
    )


# ELIMINAR CITA

@citas_bp.route("/eliminar/<int:id>")
@login_required
def eliminar(id):

    solo_admin()

    cita = Cita.query.get_or_404(id)

    db.session.delete(cita)
    db.session.commit()

    flash("Cita eliminada")

    return redirect(
        url_for("citas.listar")
    )


# APROBAR CITA

@citas_bp.route("/aprobar/<int:id>")
@login_required
def aprobar(id):

    solo_admin()

    cita = Cita.query.get_or_404(id)

    cita.estado = "Aprobada"

    db.session.commit()

    flash("Cita aprobada correctamente")

    return redirect(
        url_for("citas.listar")
    )


# RECHAZAR CITA

@citas_bp.route("/rechazar/<int:id>")
@login_required
def rechazar(id):

    solo_admin()

    cita = Cita.query.get_or_404(id)

    cita.estado = "Rechazada"

    db.session.commit()

    flash("Cita rechazada")

    return redirect(
        url_for("citas.listar")
    )