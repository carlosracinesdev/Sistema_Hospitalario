from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from extensions import db
from models.medicamento import Medicamento
from datetime import datetime
from utils.permisos import solo_admin

inventario_bp = Blueprint(
    "inventario",
    __name__,
    url_prefix="/inventario"
)

# LISTAR INVENTARIO
@inventario_bp.route("/")
@login_required
def listar():
    # Obtiene todos los medicamentos de tu base de datos
    medicamentos = Medicamento.query.all()
    return render_template("inventario/listar.html", inventario=medicamentos)


# REGISTRAR NUEVO MEDICAMENTO
@inventario_bp.route("/crear", methods=["GET", "POST"])
@login_required
def crear():
    solo_admin()
    
    if request.method == "POST":
        nombre = request.form["nombre"]
        descripcion = request.form["descripcion"]
        stock = request.form["stock"]
        fecha_vence_str = request.form["fecha_vencimiento"]

        # Conversión segura de la fecha proveniente del HTML input date
        fecha_vencimiento = None
        if fecha_vence_str:
            fecha_vencimiento = datetime.strptime(fecha_vence_str, "%Y-%m-%d").date()

        nuevo_medicamento = Medicamento(
            nombre=nombre,
            descripcion=descripcion,
            stock=int(stock) if stock else 0,
            fecha_vencimiento=fecha_vencimiento
        )

        db.session.add(nuevo_medicamento)
        db.session.commit()

        flash("Medicamento o insumo registrado correctamente")
        return redirect(url_for("inventario.listar"))

    return render_template("inventario/crear.html")


# ELIMINAR MEDICAMENTO
@inventario_bp.route("/eliminar/<int:id>")
@login_required
def eliminar(id):
    solo_admin()
    
    item = Medicamento.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    
    flash("Insumo eliminado del inventario")
    return redirect(url_for("inventario.listar"))