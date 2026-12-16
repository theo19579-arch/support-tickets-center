import json
import os
import urllib.request


def envoyer_mail_reinitialisation(destinataire, lien):
    """Envoie le mail via un script Google Apps Script (ton Gmail)."""
    donnees = {
        "secret": os.environ["SCRIPT_SECRET"],
        "destinataire": destinataire,
        "sujet": "Réinitialisation de votre mot de passe",
        "texte": f"Cliquez sur ce lien (valable 30 minutes) :\n{lien}",
    }
    requete = urllib.request.Request(
        os.environ["SCRIPT_URL"],
        data=json.dumps(donnees).encode("utf-8"),
        headers={"content-type": "application/json"},
    )
    with urllib.request.urlopen(requete, timeout=20) as reponse:
        if reponse.read().decode("utf-8") != "OK":
            raise RuntimeError("Le script Google n'a pas envoyé le mail")