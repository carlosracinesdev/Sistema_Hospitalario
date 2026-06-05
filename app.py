from flask import Flask
from config import Config
from extensions import db, login_manager, mail

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)

    login_manager.login_view = "auth.login"

    # MODELOS (Aseguramos importar Medicamento para que se cree la tabla)
    from models.rol import Rol
    from models.usuario import Usuario
    from models.paciente import Paciente
    from models.especialidad import Especialidad
    from models.medico import Medico
    from models.cita import Cita
    from models.historial import Historial
    from models.medicamento import Medicamento  # <-- IMPORTANTE AÑADIRLO AQUÍ

    @login_manager.user_loader
    def load_user(user_id):
        return Usuario.query.get(int(user_id))

    # BLUEPRINTS
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.pacientes import pacientes_bp
    from routes.medicos import medicos_bp
    from routes.citas import citas_bp
    from routes.historial import historial_bp
    from routes.inventario import inventario_bp  # <-- NUEVO
    from routes.reportes import reportes_bp      # <-- NUEVO

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(pacientes_bp)
    app.register_blueprint(medicos_bp)
    app.register_blueprint(citas_bp)
    app.register_blueprint(historial_bp)
    app.register_blueprint(inventario_bp)        # <-- REGISTRAR NUEVO
    app.register_blueprint(reportes_bp)          # <-- REGISTRAR NUEVO

    with app.app_context():
        db.create_all()

        if Rol.query.count() == 0:
            admin = Rol(id=1, nombre="Administrador")
            usuario = Rol(id=2, nombre="Usuario")
            db.session.add(admin)
            db.session.add(usuario)
            db.session.commit()

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)