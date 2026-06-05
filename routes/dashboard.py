from flask import Blueprint, render_template
from flask_login import login_required

from models.paciente import Paciente
from models.medico import Medico
from models.cita import Cita

dashboard_bp = Blueprint(
    "dashboard",
    __name__
)

@dashboard_bp.route("/dashboard")
@login_required
def dashboard():

    total_pacientes = Paciente.query.count()
    total_medicos = Medico.query.count()
    total_citas = Cita.query.count()

    citas_pendientes = Cita.query.filter_by(
        estado="Pendiente"
    ).count()

    return render_template(
        "dashboard.html",
        total_pacientes=total_pacientes,
        total_medicos=total_medicos,
        total_citas=total_citas,
        citas_pendientes=citas_pendientes
    )