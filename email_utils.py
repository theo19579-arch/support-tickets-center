import json
import os
import urllib.request


# =========================================================
# TEXTES DU MAIL : modifie-les ici.
# Garde {lien} : il sera remplacé par le lien de réinitialisation.
# =========================================================

MESSAGES = {
    "fr": {
        "sujet": "Réinitialisation de votre mot de passe STC",
        "texte": """Bonjour,

Vous avez demandé à réinitialiser le mot de passe de votre compte STC.

Choisissez un nouveau mot de passe avec ce lien (valable 30 minutes) :

{lien}

Si vous n'êtes pas à l'origine de cette demande, ignorez ce message.

L'équipe Support STC""",
    },
    "en": {
        "sujet": "Reset your STC password",
        "texte": """Hello,

You asked to reset the password of your STC account.

Choose a new password with this link (valid for 30 minutes):

{lien}

If you did not make this request, you can ignore this email.

The STC Support team""",
    },
    "es": {
        "sujet": "Restablece tu contraseña de STC",
        "texte": """Hola:

Has pedido restablecer la contraseña de tu cuenta STC.

Elige una nueva contraseña con este enlace (válido durante 30 minutos):

{lien}

Si no has hecho esta solicitud, puedes ignorar este mensaje.

El equipo de Soporte STC""",
    },
}


def envoyer_mail_reinitialisation(destinataire, lien, langue="fr"):
    """Envoie le mail via un script Google Apps Script (ton Gmail)."""
    message = MESSAGES.get(langue, MESSAGES["fr"])
    donnees = {
        "secret": os.environ["SCRIPT_SECRET"],
        "destinataire": destinataire,
        "sujet": message["sujet"],
        "texte": message["texte"].format(lien=lien),
    }
    requete = urllib.request.Request(
        os.environ["SCRIPT_URL"],
        data=json.dumps(donnees).encode("utf-8"),
        headers={"content-type": "application/json"},
    )
    with urllib.request.urlopen(requete, timeout=20) as reponse:
        if reponse.read().decode("utf-8") != "OK":
            raise RuntimeError("Le script Google n'a pas envoyé le mail")