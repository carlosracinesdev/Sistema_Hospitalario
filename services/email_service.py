from flask_mail import Message
from extensions import mail


def enviar_correo(destinatario, asunto, mensaje):

    try:

        msg = Message(
            asunto,
            recipients=[destinatario]
        )

        msg.body = mensaje

        mail.send(msg)

        return True

    except Exception as e:
        print("Error correo:", e)
        return False