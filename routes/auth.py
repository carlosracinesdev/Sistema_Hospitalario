from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db
from models.usuario import Usuario
from models.paciente import Paciente

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/")
def home():
    return redirect(url_for("auth.login"))


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        correo = request.form["correo"]
        password = request.form["password"]

        usuario = Usuario.query.filter_by(
            correo=correo
        ).first()

        if usuario and check_password_hash(
            usuario.password,
            password
        ):

            login_user(usuario)

            return redirect(
                url_for("dashboard.dashboard")
            )

        flash("Correo o contraseña incorrectos")

    return render_template("login.html")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        nombre = request.form["nombre"]
        correo = request.form["correo"]
        documento = request.form["documento"]
        telefono = request.form["telefono"]
        direccion = request.form["direccion"]

        password = generate_password_hash(
            request.form["password"]
        )

        existe = Usuario.query.filter_by(
            correo=correo
        ).first()

        if existe:

            flash("El correo ya existe")

            return redirect(
                url_for("auth.register")
            )

        usuario = Usuario(
            nombre=nombre,
            correo=correo,
            password=password,
            rol_id=4
        )

        db.session.add(usuario)
        db.session.commit()

        paciente = Paciente(
            usuario_id=usuario.id,
            documento=documento,
            nombres=nombre,
            apellidos="",
            telefono=telefono,
            direccion=direccion,
            correo=correo
        )

        db.session.add(paciente)
        db.session.commit()

        flash("Usuario registrado correctamente")

        return redirect(
            url_for("auth.login")
        )

    return render_template("register.html")


@auth_bp.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(
        url_for("auth.login")
    )