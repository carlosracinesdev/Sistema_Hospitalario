from flask_login import current_user
from flask import abort

def solo_admin():

    if current_user.rol_id != 1:
        abort(403)