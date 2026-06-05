from flask import Blueprint, render_template
from flask_login import login_required
from models.paciente import Paciente
from models.medico import Medico
from models.cita import Cita
from models.medicamento import Medicamento
from utils.permisos import solo_admin

reportes_bp = Blueprint(
    "reportes",
    __name__,
    url_prefix="/reportes"
)

@reportes_bp.route("/")
@login_required
def index():
    solo_admin()
    
    # Consultas de conteo directo de tus tablas existentes
    total_pacientes = Paciente.query.count()
    total_medicos = Medico.query.count()
    total_citas = Cita.query.count()
    
    # Filtros calculados dinámicamente
    citas_pendientes = Cita.query.filter_by(estado="Pendiente").count()
    citas_aprobadas = Cita.query.filter_by(estado="Aprobada").count()
    
    # Alerta automática de stock crítico (Por ejemplo, menos de 10 unidades)
    insumos_criticos = Medicamento.query.filter(Medicamento.stock <= 10).count()

    return render_template(
        "reportes.html",
        pacientes=total_pacientes,
        medicos=total_medicos,
        citas=total_citas,
        pendientes=citas_pendientes,
        aprobadas=citas_aprobadas,
        criticos=insumos_criticos
    )