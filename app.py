from flask import (
    Flask, render_template, request, jsonify,
    redirect, url_for, session, flash
)
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from datetime import datetime
from urllib.parse import urlsplit, parse_qs
import secrets
import os
import mysql.connector
import re
import hashlib

from database import obtenir_connexion, creer_tables
from email_utils import envoyer_mail_reinitialisation


# =========================================================
# CONFIGURATION
# =========================================1================

app = Flask(__name__)

# Adresse publique HTTPS en production ; laisser vide en développement local.
PUBLIC_BASE_URL = os.environ.get("PUBLIC_BASE_URL", "").rstrip("/")

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("HTTPS_ONLY", "0") == "1"
)

if not app.config["SECRET_KEY"]:
    raise RuntimeError("Définis la variable d'environnement SECRET_KEY.")

creer_tables()


# =========================================================
# LANGUES ET TRADUCTIONS
# =========================================================

LANGUES = {
    "fr": "Français",
    "en": "English",
    "es": "Español"
}

TRADUCTIONS = {
    "fr": {
        "Votre support informatique, simplifié.": "Votre support informatique, simplifié.",
        "Espace administrateur": "Espace administrateur",
        "Signaler un problème": "Signaler un problème",
        "Remplissez ce formulaire pour signaler un incident informatique.": "Remplissez ce formulaire pour signaler un incident informatique.",
        "Titre du problème": "Titre du problème",
        "Adresse e-mail": "Adresse e-mail",
        "Description": "Description",
        "Catégorie": "Catégorie",
        "Poste informatique": "Poste informatique",
        "Réseau": "Réseau",
        "Logiciel": "Logiciel",
        "Imprimante": "Imprimante",
        "Messagerie": "Messagerie",
        "Téléphonie": "Téléphonie",
        "Périphériques": "Périphériques",
        "Sécurité informatique": "Sécurité informatique",
        "Comptes et accès": "Comptes et accès",
        "Serveur": "Serveur",
        "Sauvegarde": "Sauvegarde",
        "Autre": "Autre",
        "Priorité": "Priorité",
        "Basse": "Basse",
        "Normale": "Normale",
        "Haute": "Haute",
        "Créer le ticket": "Créer le ticket",
        "Ticket créé avec succès !": "Ticket créé avec succès !",
        "Erreur de connexion au serveur.": "Erreur de connexion au serveur.",
        "Jeton de sécurité invalide.": "Jeton de sécurité invalide.",
        "Votre session a expiré. Réessayez.": "Votre session a expiré. Réessayez.",
        "Connexion requise.": "Connexion requise.",
        "Votre compte n'existe plus.": "Votre compte n'existe plus.",
        "Accès interdit.": "Accès interdit.",
        "Accès réservé au super-administrateur.": "Accès réservé au super-administrateur.",
        "Données invalides.": "Données invalides.",
        "Le titre est obligatoire.": "Le titre est obligatoire.",
        "Le titre ne doit pas dépasser 100 caractères.": "Le titre ne doit pas dépasser 100 caractères.",
        "L'adresse e-mail est obligatoire.": "L'adresse e-mail est obligatoire.",
        "L'adresse e-mail est invalide.": "L'adresse e-mail est invalide.",
        "La description est obligatoire.": "La description est obligatoire.",
        "La catégorie est invalide.": "La catégorie est invalide.",
        "La priorité est invalide.": "La priorité est invalide.",
        "Statut invalide.": "Statut invalide.",
        "Ticket introuvable.": "Ticket introuvable.",
        "Données JSON invalides.": "Données JSON invalides.",
        "Identifiant obligatoire.": "Identifiant obligatoire.",
        "Identifiant trop long.": "Identifiant trop long.",
        "Le mot de passe doit contenir au moins 10 caractères.": "Le mot de passe doit contenir au moins 10 caractères.",
        "Cet identifiant existe déjà.": "Cet identifiant existe déjà.",
        "Administrateur créé.": "Administrateur créé.",
        "Tous les champs sont obligatoires.": "Tous les champs sont obligatoires.",
        "Le nouveau mot de passe doit contenir au moins 10 caractères.": "Le nouveau mot de passe doit contenir au moins 10 caractères.",
        "Les nouveaux mots de passe ne correspondent pas.": "Les nouveaux mots de passe ne correspondent pas.",
        "L'ancien mot de passe est incorrect.": "L'ancien mot de passe est incorrect.",
        "Votre mot de passe a été modifié.": "Votre mot de passe a été modifié.",
        "Vous ne pouvez pas supprimer votre propre compte.": "Vous ne pouvez pas supprimer votre propre compte.",
        "Administrateur introuvable.": "Administrateur introuvable.",
        "Seuls les administrateurs secondaires peuvent être supprimés.": "Seuls les administrateurs secondaires peuvent être supprimés.",
        "La suppression a échoué.": "La suppression a échoué.",
        "Le compte administrateur a été supprimé.": "Le compte administrateur a été supprimé.",
        "Identifiant obligatoire et mot de passe de 10 caractères minimum.": "Identifiant obligatoire et mot de passe de 10 caractères minimum.",
        "Les mots de passe ne correspondent pas.": "Les mots de passe ne correspondent pas.",
        "Le super-administrateur existe déjà.": "Le super-administrateur existe déjà.",
        "Super-administrateur créé.": "Super-administrateur créé.",
        "Identifiant ou mot de passe incorrect.": "Identifiant ou mot de passe incorrect.",
        "Vous êtes déconnecté.": "Vous êtes déconnecté.",
        "Compte créé avec succès. Vous pouvez vous connecter.": "Compte créé avec succès. Vous pouvez vous connecter.",
        "Une demande de réinitialisation a été prise en compte si le compte existe.": "Une demande de réinitialisation a été prise en compte si le compte existe.",
        "Bienvenue": "Bienvenue",
        "Choisir la langue": "Choisir la langue",
        "Déconnexion": "Déconnexion",
        "Changer la langue": "Changer la langue",
    },

    "en": {
        "Votre support informatique, simplifié.": "Your IT support, made simple.",
        "Espace administrateur": "Administrator area",
        "Signaler un problème": "Report a problem",
        "Remplissez ce formulaire pour signaler un incident informatique.": "Fill in this form to report an IT incident.",
        "Titre du problème": "Problem title",
        "Adresse e-mail": "Email address",
        "Description": "Description",
        "Catégorie": "Category",
        "Poste informatique": "Computer workstation",
        "Réseau": "Network",
        "Logiciel": "Software",
        "Imprimante": "Printer",
        "Messagerie": "Email",
        "Téléphonie": "Telephony",
        "Périphériques": "Peripherals",
        "Sécurité informatique": "IT security",
        "Comptes et accès": "Accounts and access",
        "Serveur": "Server",
        "Sauvegarde": "Backup",
        "Autre": "Other",
        "Priorité": "Priority",
        "Basse": "Low",
        "Normale": "Normal",
        "Haute": "High",
        "Créer le ticket": "Create ticket",
        "Ticket créé avec succès !": "Ticket created successfully!",
        "Erreur de connexion au serveur.": "Unable to connect to the server.",
        "Jeton de sécurité invalide.": "Invalid security token.",
        "Votre session a expiré. Réessayez.": "Your session has expired. Please try again.",
        "Connexion requise.": "Login required.",
        "Votre compte n'existe plus.": "Your account no longer exists.",
        "Accès interdit.": "Access denied.",
        "Accès réservé au super-administrateur.": "Access restricted to the super administrator.",
        "Données invalides.": "Invalid data.",
        "Le titre est obligatoire.": "The title is required.",
        "Le titre ne doit pas dépasser 100 caractères.": "The title must not exceed 100 characters.",
        "L'adresse e-mail est obligatoire.": "Email address is required.",
        "L'adresse e-mail est invalide.": "Invalid email address.",
        "La description est obligatoire.": "Description is required.",
        "La catégorie est invalide.": "Invalid category.",
        "La priorité est invalide.": "Invalid priority.",
        "Statut invalide.": "Invalid status.",
        "Ticket introuvable.": "Ticket not found.",
        "Données JSON invalides.": "Invalid JSON data.",
        "Identifiant obligatoire.": "Username is required.",
        "Identifiant trop long.": "Username is too long.",
        "Le mot de passe doit contenir au moins 10 caractères.": "The password must contain at least 10 characters.",
        "Cet identifiant existe déjà.": "This username already exists.",
        "Administrateur créé.": "Administrator created.",
        "Tous les champs sont obligatoires.": "All fields are required.",
        "Le nouveau mot de passe doit contenir au moins 10 caractères.": "The new password must contain at least 10 characters.",
        "Les nouveaux mots de passe ne correspondent pas.": "The new passwords do not match.",
        "L'ancien mot de passe est incorrect.": "The current password is incorrect.",
        "Votre mot de passe a été modifié.": "Your password has been changed.",
        "Vous ne pouvez pas supprimer votre propre compte.": "You cannot delete your own account.",
        "Administrateur introuvable.": "Administrator not found.",
        "Seuls les administrateurs secondaires peuvent être supprimés.": "Only secondary administrators can be deleted.",
        "La suppression a échoué.": "Deletion failed.",
        "Le compte administrateur a été supprimé.": "The administrator account has been deleted.",
        "Identifiant obligatoire et mot de passe de 10 caractères minimum.": "A username and a password of at least 10 characters are required.",
        "Les mots de passe ne correspondent pas.": "The passwords do not match.",
        "Le super-administrateur existe déjà.": "The super administrator already exists.",
        "Super-administrateur créé.": "Super administrator created.",
        "Identifiant ou mot de passe incorrect.": "Incorrect username or password.",
        "Vous êtes déconnecté.": "You have been logged out.",
        "Compte créé avec succès. Vous pouvez vous connecter.": "Account created successfully. You can now log in.",
        "Une demande de réinitialisation a été prise en compte si le compte existe.": "A reset request has been received if the account exists.",
        "Bienvenue": "Welcome",
        "Choisir la langue": "Choose language",
        "Déconnexion": "Log out",
        "Changer la langue": "Change language",
    },

    "es": {
        "Votre support informatique, simplifié.": "Tu soporte informático, simplificado.",
        "Espace administrateur": "Área de administración",
        "Signaler un problème": "Informar de un problema",
        "Remplissez ce formulaire pour signaler un incident informatique.": "Rellena este formulario para informar de un incidente informático.",
        "Titre du problème": "Título del problema",
        "Adresse e-mail": "Correo electrónico",
        "Description": "Descripción",
        "Catégorie": "Categoría",
        "Poste informatique": "Equipo informático",
        "Réseau": "Red",
        "Logiciel": "Software",
        "Imprimante": "Impresora",
        "Messagerie": "Correo electrónico",
        "Téléphonie": "Telefonía",
        "Périphériques": "Periféricos",
        "Sécurité informatique": "Seguridad informática",
        "Comptes et accès": "Cuentas y accesos",
        "Serveur": "Servidor",
        "Sauvegarde": "Copia de seguridad",
        "Autre": "Otro",
        "Priorité": "Prioridad",
        "Basse": "Baja",
        "Normale": "Normal",
        "Haute": "Alta",
        "Créer le ticket": "Crear ticket",
        "Ticket créé avec succès !": "¡Ticket creado correctamente!",
        "Erreur de connexion au serveur.": "Error de conexión con el servidor.",
        "Jeton de sécurité invalide.": "Token de seguridad no válido.",
        "Votre session a expiré. Réessayez.": "Tu sesión ha caducado. Inténtalo de nuevo.",
        "Connexion requise.": "Se requiere iniciar sesión.",
        "Votre compte n'existe plus.": "Tu cuenta ya no existe.",
        "Accès interdit.": "Acceso denegado.",
        "Accès réservé au super-administrateur.": "Acceso reservado al superadministrador.",
        "Données invalides.": "Datos no válidos.",
        "Le titre est obligatoire.": "El título es obligatorio.",
        "Le titre ne doit pas dépasser 100 caractères.": "El título no debe superar los 100 caracteres.",
        "L'adresse e-mail est obligatoire.": "El correo electrónico es obligatorio.",
        "L'adresse e-mail est invalide.": "La dirección de correo electrónico no es válida.",
        "La description est obligatoire.": "La descripción es obligatoria.",
        "La catégorie est invalide.": "La categoría no es válida.",
        "La priorité est invalide.": "La prioridad no es válida.",
        "Statut invalide.": "Estado no válido.",
        "Ticket introuvable.": "Ticket no encontrado.",
        "Données JSON invalides.": "Datos JSON no válidos.",
        "Identifiant obligatoire.": "El nombre de usuario es obligatorio.",
        "Identifiant trop long.": "El nombre de usuario es demasiado largo.",
        "Le mot de passe doit contenir au moins 10 caractères.": "La contraseña debe tener al menos 10 caracteres.",
        "Cet identifiant existe déjà.": "Este nombre de usuario ya existe.",
        "Administrateur créé.": "Administrador creado.",
        "Tous les champs sont obligatoires.": "Todos los campos son obligatorios.",
        "Le nouveau mot de passe doit contenir au moins 10 caractères.": "La nueva contraseña debe tener al menos 10 caracteres.",
        "Les nouveaux mots de passe ne correspondent pas.": "Las nuevas contraseñas no coinciden.",
        "L'ancien mot de passe est incorrect.": "La contraseña actual es incorrecta.",
        "Votre mot de passe a été modifié.": "Tu contraseña ha sido modificada.",
        "Vous ne pouvez pas supprimer votre propre compte.": "No puedes eliminar tu propia cuenta.",
        "Administrateur introuvable.": "Administrador no encontrado.",
        "Seuls les administrateurs secondaires peuvent être supprimés.": "Solo se pueden eliminar los administradores secundarios.",
        "La suppression a échoué.": "La eliminación ha fallado.",
        "Le compte administrateur a été supprimé.": "La cuenta de administrador ha sido eliminada.",
        "Identifiant obligatoire et mot de passe de 10 caractères minimum.": "Se requiere un nombre de usuario y una contraseña de al menos 10 caracteres.",
        "Les mots de passe ne correspondent pas.": "Las contraseñas no coinciden.",
        "Le super-administrateur existe déjà.": "El superadministrador ya existe.",
        "Super-administrateur créé.": "Superadministrador creado.",
        "Identifiant ou mot de passe incorrect.": "Nombre de usuario o contraseña incorrectos.",
        "Vous êtes déconnecté.": "Has cerrado sesión.",
        "Compte créé avec succès. Vous pouvez vous connecter.": "Cuenta creada correctamente. Ya puedes iniciar sesión.",
        "Une demande de réinitialisation a été prise en compte si le compte existe.": "Se ha recibido una solicitud si la cuenta existe.",
        "Bienvenue": "Bienvenido/a",
        "Choisir la langue": "Elegir idioma",
        "Déconnexion": "Cerrar sesión",
        "Changer la langue": "Cambiar idioma",
    }
}


def traduire(texte):
    langue = session.get("langue", "fr")
    return TRADUCTIONS.get(langue, TRADUCTIONS["fr"]).get(texte, texte)


@app.before_request
def definir_langue():
    if session.get("langue", "fr") not in LANGUES:
        session["langue"] = "fr"


@app.route("/changer-langue", methods=["POST"])
def changer_langue():
    langue = request.form.get("langue", "fr").strip().lower()
    if langue not in LANGUES:
        langue = "fr"

    session["langue"] = langue
    session.modified = True

    destination = request.form.get("destination", "")
    morceaux = urlsplit(destination)

    routes_autorisees = {
        url_for("accueil"),
        url_for("connexion"),
        url_for("connexion_utilisateur"),
        url_for("initialiser"),
        url_for("admin"),
        url_for("utilisateur"),
        url_for("inscription"),
        url_for("mot_de_passe_oublie")
    }

    if (
        morceaux.scheme == ""
        and morceaux.netloc == ""
        and morceaux.path in routes_autorisees
    ):
        if morceaux.path == url_for("connexion"):
            parametres = parse_qs(morceaux.query)
            espace = parametres.get("espace", [""])[0]
            if espace in ("admin", "utilisateur"):
                return redirect(url_for("connexion", espace=espace))
        return redirect(morceaux.path)

    return redirect(url_for("accueil"))


@app.context_processor
def injecter_langue():
    langue = session.get("langue", "fr")
    return {
        "langue_actuelle": langue,
        "langues_disponibles": LANGUES,
        "tr": traduire,
        "traductions": TRADUCTIONS.get(langue, TRADUCTIONS["fr"])
    }


STATUTS = ["ouvert", "en cours", "résolu"]

CATEGORIES = [
    "poste", "réseau", "logiciel", "imprimante",
    "messagerie", "téléphonie", "périphériques",
    "sécurité informatique", "comptes et accès",
    "serveur", "sauvegarde", "autre"
]

PRIORITES = ["basse", "normale", "haute"]


# =========================================================
# PROTECTION CSRF
# =========================================================

@app.before_request
def verifier_csrf():
    if request.method in ["POST", "PATCH", "DELETE"]:
        token = session.get("csrf_token")
        token_recu = (
            request.headers.get("X-CSRF-Token")
            or request.form.get("csrf_token")
        )

        if not token or not token_recu or not secrets.compare_digest(
            token, token_recu
        ):
            print(
                "STC - ERREUR CSRF : formulaire bloqué :",
                request.path,
                flush=True
            )

            if request.is_json or request.path.startswith("/api/"):
                return jsonify({
                    "erreur": traduire("Jeton de sécurité invalide.")
                }), 403

            flash(
                traduire("Votre session a expiré. Réessayez."),
                "erreur"
            )
            return redirect(url_for("connexion"))


@app.context_processor
def injecter_csrf():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return {"csrf_token": session["csrf_token"]}


# =========================================================
# AUTHENTIFICATION ET AUTORISATIONS
# =========================================================

def connexion_requise(fonction):
    @wraps(fonction)
    def wrapper(*args, **kwargs):
        utilisateur_id = session.get("utilisateur_id")

        if not utilisateur_id:
            if request.path.startswith("/api/") or request.is_json:
                return jsonify({
                    "erreur": traduire("Connexion requise.")
                }), 401
            return redirect(url_for("connexion"))

        connexion_db = obtenir_connexion()
        try:
            utilisateur = connexion_db.execute(
                "SELECT id, role FROM utilisateurs WHERE id = ?",
                (utilisateur_id,)
            ).fetchone()
        finally:
            connexion_db.close()

        if not utilisateur:
            session.clear()
            if request.path.startswith("/api/") or request.is_json:
                return jsonify({
                    "erreur": traduire("Votre compte n'existe plus.")
                }), 401
            return redirect(url_for("connexion"))

        session["role"] = utilisateur["role"]
        return fonction(*args, **kwargs)

    return wrapper


def admin_requis(fonction):
    @wraps(fonction)
    @connexion_requise
    def wrapper(*args, **kwargs):
        if session.get("role") not in ("admin", "super_admin"):
            if request.path.startswith("/api/") or request.is_json:
                return jsonify({
                    "erreur": traduire("Accès interdit.")
                }), 403
            flash(traduire("Accès interdit."), "erreur")
            return redirect(url_for("utilisateur"))
        return fonction(*args, **kwargs)
    return wrapper


def super_admin_requis(fonction):
    @wraps(fonction)
    @connexion_requise
    def wrapper(*args, **kwargs):
        if session.get("role") != "super_admin":
            if request.path.startswith("/api/") or request.is_json:
                return jsonify({
                    "erreur": traduire("Accès interdit.")
                }), 403
            flash(
                traduire("Accès réservé au super-administrateur."),
                "erreur"
            )
            return redirect(url_for("admin"))
        return fonction(*args, **kwargs)
    return wrapper


# =========================================================
# ACCUEIL
# =========================================================

@app.route("/")
def accueil():
    if "utilisateur_id" not in session:
        return redirect(url_for("connexion"))

    role = session.get("role")
    if role in ("admin", "super_admin"):
        return redirect(url_for("admin"))
    if role == "utilisateur":
        return redirect(url_for("utilisateur"))

    session.clear()
    return redirect(url_for("connexion"))


# =========================================================
# INITIALISATION DU SUPER-ADMINISTRATEUR
# =========================================================

@app.route("/initialiser", methods=["GET", "POST"])
def initialiser():
    connexion_db = obtenir_connexion()
    try:
        existe = connexion_db.execute(
            "SELECT id FROM utilisateurs WHERE role = 'super_admin'"
        ).fetchone()
    finally:
        connexion_db.close()

    if existe:
        return redirect(url_for("connexion"))

    if request.method == "POST":
        identifiant = request.form.get("identifiant", "").strip()
        mot_de_passe = request.form.get("mot_de_passe", "")
        confirmation = request.form.get("confirmation", "")

        if not identifiant or len(identifiant) > 50 or len(mot_de_passe) < 10:
            flash(
                traduire(
                    "Identifiant obligatoire et mot de passe de 10 caractères minimum."
                ),
                "erreur"
            )
        elif mot_de_passe != confirmation:
            flash(
                traduire("Les mots de passe ne correspondent pas."),
                "erreur"
            )
        else:
            connexion_db = obtenir_connexion()
            try:
                connexion_db.execute("START TRANSACTION")
                existe = connexion_db.execute(
                    "SELECT id FROM utilisateurs WHERE role = 'super_admin'"
                ).fetchone()

                if existe:
                    flash(
                        traduire("Le super-administrateur existe déjà."),
                        "erreur"
                    )
                else:
                    connexion_db.execute("""
                        INSERT INTO utilisateurs
                        (identifiant, mot_de_passe, role)
                        VALUES (?, ?, 'super_admin')
                    """, (
                        identifiant,
                        generate_password_hash(mot_de_passe)
                    ))
                    connexion_db.commit()
                    flash(traduire("Super-administrateur créé."), "succes")
                    return redirect(url_for("connexion"))

            except mysql.connector.IntegrityError:
                connexion_db.rollback()
                flash(traduire("Cet identifiant existe déjà."), "erreur")
            finally:
                connexion_db.close()

    return render_template("initialiser.html")


# =========================================================
# CONNEXION
# =========================================================

@app.route("/connexion", methods=["GET", "POST"])
def connexion():
    if "utilisateur_id" in session:
        role = session.get("role")
        if role in ("admin", "super_admin"):
            return redirect(url_for("admin"))
        if role == "utilisateur":
            return redirect(url_for("utilisateur"))

    if request.method == "POST":
        identifiant = request.form.get("identifiant", "").strip()
        mot_de_passe = request.form.get("mot_de_passe", "")

        connexion_db = obtenir_connexion()
        try:
            utilisateur = connexion_db.execute("""
                SELECT *
                FROM utilisateurs
                WHERE identifiant = ?
                AND role IN ('utilisateur', 'admin', 'super_admin')
            """, (identifiant,)).fetchone()
        finally:
            connexion_db.close()

        if utilisateur and check_password_hash(
            utilisateur["mot_de_passe"], mot_de_passe
        ):
            langue = session.get("langue", "fr")
            role = utilisateur["role"]

            session.clear()
            session["langue"] = langue
            session["utilisateur_id"] = utilisateur["id"]
            session["identifiant"] = utilisateur["identifiant"]
            session["role"] = role
            session["csrf_token"] = secrets.token_urlsafe(32)

            if role in ("admin", "super_admin"):
                return redirect(url_for("admin"))
            return redirect(url_for("utilisateur"))

        flash(
            traduire("Identifiant ou mot de passe incorrect."),
            "erreur"
        )

    return render_template("connexion.html")


@app.route("/connexion-utilisateur")
def connexion_utilisateur():
    return redirect(url_for("connexion"))


# =========================================================
# INSCRIPTION UTILISATEUR
# =========================================================

@app.route("/inscription", methods=["GET", "POST"])
def inscription():
    if "utilisateur_id" in session:
        if session.get("role") == "utilisateur":
            return redirect(url_for("utilisateur"))
        return redirect(url_for("admin"))

    if request.method == "POST":
        identifiant = request.form.get("identifiant", "").strip()
        email = request.form.get("email", "").strip().lower()
        mot_de_passe = request.form.get("mot_de_passe", "")
        confirmation = request.form.get("confirmation", "")

        if not identifiant or not email or not mot_de_passe or not confirmation:
            flash(traduire("Tous les champs sont obligatoires."), "erreur")
            return render_template("inscription.html")

        if len(identifiant) > 50:
            flash(traduire("Identifiant trop long."), "erreur")
            return render_template("inscription.html")

        if len(mot_de_passe) < 10:
            flash(
                traduire("Le mot de passe doit contenir au moins 10 caractères."),
                "erreur"
            )
            return render_template("inscription.html")

        if mot_de_passe != confirmation:
            flash(
                traduire("Les mots de passe ne correspondent pas."),
                "erreur"
            )
            return render_template("inscription.html")

        if len(email) > 254 or not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+", email
        ):
            flash(traduire("L'adresse e-mail est invalide."), "erreur")
            return render_template("inscription.html")

        connexion_db = obtenir_connexion()
        try:
            existant = connexion_db.execute("""
                SELECT id FROM utilisateurs
                WHERE identifiant = ? OR email = ?
            """, (identifiant, email)).fetchone()

            if existant:
                flash(traduire("Cet identifiant existe déjà."), "erreur")
                return render_template("inscription.html")

            connexion_db.execute("""
                INSERT INTO utilisateurs
                (identifiant, mot_de_passe, role, email)
                VALUES (?, ?, 'utilisateur', ?)
            """, (
                identifiant,
                generate_password_hash(mot_de_passe),
                email
            ))
            connexion_db.commit()

        except mysql.connector.IntegrityError:
            connexion_db.rollback()
            flash(traduire("Cet identifiant existe déjà."), "erreur")
            return render_template("inscription.html")
        finally:
            connexion_db.close()

        flash(
            traduire("Compte créé avec succès. Vous pouvez vous connecter."),
            "succes"
        )
        return redirect(url_for("connexion"))

    return render_template("inscription.html")


# =========================================================
# MOT DE PASSE OUBLIÉ - ENVOI PAR SCRIPT GOOGLE
# =========================================================

@app.route("/mot-de-passe-oublie", methods=["GET", "POST"])
def mot_de_passe_oublie():
    print(
        "STC - ROUTE MOT DE PASSE OUBLIÉ :",
        request.method,
        flush=True
    )

    if request.method == "POST":
        print("STC - FORMULAIRE REÇU", flush=True)
        email = request.form.get("email", "").strip().lower()

        print(
            "STC - Adresse reçue :",
            "présente" if email else "absente",
            flush=True
        )

        connexion_db = None
        jeton_hash = None

        try:
            if (
                not email
                or len(email) > 254
                or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)
            ):
                print("STC - Adresse e-mail vide ou invalide.", flush=True)
                flash("Adresse e-mail invalide.", "erreur")
                return render_template("mot_de_passe_oublie.html")

            print("STC - Connexion à la base de données...", flush=True)
            connexion_db = obtenir_connexion()

            # L'adresse du super-administrateur est définie sur Railway.
            email_super_admin = os.environ.get(
                "SUPER_ADMIN_EMAIL", ""
            ).strip().lower()

            if email_super_admin and email == email_super_admin:
                utilisateur = connexion_db.execute("""
                    SELECT id
                    FROM utilisateurs
                    WHERE role = 'super_admin'
                """).fetchone()
            else:
                utilisateur = connexion_db.execute("""
                    SELECT id
                    FROM utilisateurs
                    WHERE email = ?
                      AND role = 'utilisateur'
                """, (email,)).fetchone()

            # Ne pas révéler si l'adresse correspond à un compte.
            if not utilisateur:
                print(
                    "STC - Aucun compte utilisateur correspondant à cette adresse.",
                    flush=True
                )
            else:
                print("STC - Compte utilisateur trouvé.", flush=True)

                jeton = secrets.token_urlsafe(32)
                jeton_hash = hashlib.sha256(
                    jeton.encode("utf-8")
                ).hexdigest()

                connexion_db.execute("""
                    UPDATE reinitialisations_mot_de_passe
                    SET utilise = TRUE
                    WHERE utilisateur_id = ?
                      AND utilise = FALSE
                """, (utilisateur["id"],))

                connexion_db.execute("""
                    INSERT INTO reinitialisations_mot_de_passe
                    (
                        utilisateur_id,
                        jeton_hash,
                        date_expiration,
                        utilise
                    )
                    VALUES (
                        ?,
                        ?,
                        DATE_ADD(NOW(), INTERVAL 30 MINUTE),
                        FALSE
                    )
                """, (utilisateur["id"], jeton_hash))

                connexion_db.commit()
                print("STC - Jeton créé en base de données.", flush=True)

                chemin_lien = url_for(
                    "reinitialiser_mot_de_passe",
                    jeton=jeton
                )
                if PUBLIC_BASE_URL:
                    lien = PUBLIC_BASE_URL + chemin_lien
                else:
                    lien = url_for(
                        "reinitialiser_mot_de_passe",
                        jeton=jeton,
                        _external=True
                    )

                envoyer_mail_reinitialisation(
                    email, lien, session.get("langue", "fr")
                )

                print("STC - EMAIL ENVOYÉ AVEC SUCCÈS.", flush=True)

        except Exception as erreur:
            if connexion_db:
                try:
                    connexion_db.rollback()
                except Exception:
                    pass

            print(
                "STC - ERREUR MOT DE PASSE OUBLIÉ :",
                type(erreur).__name__,
                str(erreur),
                flush=True
            )

            # Si l'envoi échoue, supprimer le jeton créé pour éviter
            # qu'un lien non reçu reste utilisable.
            if connexion_db and jeton_hash:
                try:
                    connexion_db.execute("""
                        DELETE FROM reinitialisations_mot_de_passe
                        WHERE jeton_hash = ?
                    """, (jeton_hash,))
                    connexion_db.commit()
                    print("STC - Jeton temporaire supprimé.", flush=True)
                except Exception as erreur_suppression:
                    connexion_db.rollback()
                    print(
                        "STC - ÉCHEC DU NETTOYAGE DU JETON :",
                        type(erreur_suppression).__name__,
                        str(erreur_suppression),
                        flush=True
                    )

        finally:
            if connexion_db:
                connexion_db.close()

        flash(
            traduire(
                "Une demande de réinitialisation a été prise en compte si le compte existe."
            ),
            "succes"
        )

    return render_template("mot_de_passe_oublie.html")


# RÉINITIALISATION DU MOT DE PASSE
# =========================================================

@app.route(
    "/reinitialiser-mot-de-passe/<jeton>",
    methods=["GET", "POST"]
)
def reinitialiser_mot_de_passe(jeton):

    jeton_hash = hashlib.sha256(
        jeton.encode("utf-8")
    ).hexdigest()

    if request.method == "POST":
        mot_de_passe = request.form.get("mot_de_passe", "")
        confirmation = request.form.get("confirmation", "")

        if len(mot_de_passe) < 10:
            flash(
                "Le mot de passe doit contenir au moins 10 caractères.",
                "erreur"
            )
            return render_template("reinitialiser_mot_de_passe.html")

        if mot_de_passe != confirmation:
            flash(
                "Les mots de passe ne correspondent pas.",
                "erreur"
            )
            return render_template("reinitialiser_mot_de_passe.html")

        connexion_db = obtenir_connexion()

        try:
            connexion_db.execute("START TRANSACTION")

            demande = connexion_db.execute("""
                SELECT id, utilisateur_id
                FROM reinitialisations_mot_de_passe
                WHERE jeton_hash = ?
                  AND utilise = FALSE
                  AND date_expiration > NOW()
                FOR UPDATE
            """, (jeton_hash,)).fetchone()

            if not demande:
                connexion_db.rollback()
                flash(
                    "Ce lien est invalide ou a expiré.",
                    "erreur"
                )
                return redirect(url_for("mot_de_passe_oublie"))

            connexion_db.execute("""
                UPDATE utilisateurs
                SET mot_de_passe = ?
                WHERE id = ?
            """, (
                generate_password_hash(mot_de_passe),
                demande["utilisateur_id"]
            ))

            connexion_db.execute("""
                UPDATE reinitialisations_mot_de_passe
                SET utilise = TRUE
                WHERE id = ?
            """, (demande["id"],))

            connexion_db.commit()

            flash(
                "Votre mot de passe a été modifié.",
                "succes"
            )
            return redirect(url_for("connexion"))

        except Exception:
            connexion_db.rollback()
            raise

        finally:
            connexion_db.close()

    return render_template("reinitialiser_mot_de_passe.html")


# =========================================================
# ESPACE UTILISATEUR
# =========================================================

@app.route("/utilisateur")
@connexion_requise
def utilisateur():
    if session.get("role") != "utilisateur":
        return redirect(url_for("admin"))

    connexion_db = obtenir_connexion()
    try:
        utilisateur_connecte = connexion_db.execute("""
            SELECT id, identifiant, email
            FROM utilisateurs
            WHERE id = ?
        """, (session["utilisateur_id"],)).fetchone()

        if not utilisateur_connecte:
            session.clear()
            return redirect(url_for("connexion"))

        tickets = connexion_db.execute("""
            SELECT * FROM tickets
            WHERE utilisateur_id = ?
            ORDER BY id DESC
        """, (session["utilisateur_id"],)).fetchall()

        return render_template(
            "utilisateur.html",
            utilisateur=utilisateur_connecte,
            tickets=tickets
        )
    finally:
        connexion_db.close()


# =========================================================
# DÉCONNEXION
# =========================================================

@app.route("/deconnexion", methods=["POST"])
@connexion_requise
def deconnexion():
    langue = session.get("langue", "fr")
    session.clear()
    session["langue"] = langue
    flash(traduire("Vous êtes déconnecté."), "succes")
    return redirect(url_for("connexion"))


# =========================================================
# ESPACE ADMINISTRATEUR
# =========================================================

@app.route("/admin")
@admin_requis
def admin():
    return render_template("admin.html")


# =========================================================
# VALIDATION DES TICKETS
# =========================================================

def valider_ticket(donnees):
    erreurs = {}

    if not isinstance(donnees, dict):
        return None, {"general": traduire("Données invalides.")}

    titre = donnees.get("titre")
    email = donnees.get("email")
    description = donnees.get("description")
    categorie = donnees.get("categorie")
    priorite = donnees.get("priorite")

    titre = titre.strip() if isinstance(titre, str) else ""
    email = email.strip() if isinstance(email, str) else ""
    description = description.strip() if isinstance(description, str) else ""

    if not titre:
        erreurs["titre"] = traduire("Le titre est obligatoire.")
    elif len(titre) > 100:
        erreurs["titre"] = traduire(
            "Le titre ne doit pas dépasser 100 caractères."
        )

    if not email:
        erreurs["email"] = traduire("L'adresse e-mail est obligatoire.")
    elif len(email) > 254 or not re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+", email
    ):
        erreurs["email"] = traduire("L'adresse e-mail est invalide.")

    if not description:
        erreurs["description"] = traduire("La description est obligatoire.")

    if isinstance(categorie, str):
        categorie = categorie.strip().lower()

    if categorie not in CATEGORIES:
        erreurs["categorie"] = traduire("La catégorie est invalide.")

    if priorite not in PRIORITES:
        erreurs["priorite"] = traduire("La priorité est invalide.")

    if erreurs:
        return None, erreurs

    return {
        "titre": titre,
        "email": email,
        "description": description,
        "categorie": categorie,
        "priorite": priorite
    }, None


# =========================================================
# API TICKETS
# =========================================================

@app.route("/api/tickets", methods=["GET"])
@admin_requis
def obtenir_tickets():
    connexion_db = obtenir_connexion()
    try:
        tickets = connexion_db.execute("""
            SELECT * FROM tickets
            ORDER BY id DESC
        """).fetchall()
    finally:
        connexion_db.close()

    return jsonify([dict(ticket) for ticket in tickets]), 200


@app.route("/api/tickets", methods=["POST"])
@connexion_requise
def creer_ticket():
    if session.get("role") != "utilisateur":
        return jsonify({
            "erreur": traduire("Accès interdit.")
        }), 403

    donnees = request.get_json(silent=True)
    ticket, erreurs = valider_ticket(donnees)

    if erreurs:
        return jsonify({"erreurs": erreurs}), 400

    connexion_db = obtenir_connexion()
    try:
        curseur = connexion_db.execute("""
            INSERT INTO tickets
            (utilisateur_id, titre, email, description, categorie,
             priorite, statut, date_creation)
            VALUES (?, ?, ?, ?, ?, ?, 'ouvert', ?)
        """, (
            session["utilisateur_id"],
            ticket["titre"],
            ticket["email"],
            ticket["description"],
            ticket["categorie"],
            ticket["priorite"],
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        connexion_db.commit()

        nouveau_ticket = connexion_db.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (curseur.lastrowid,)
        ).fetchone()

        resultat = dict(nouveau_ticket)
    finally:
        connexion_db.close()

    return jsonify(resultat), 201


@app.route("/api/tickets/<int:ticket_id>", methods=["PATCH"])
@admin_requis
def modifier_ticket(ticket_id):
    donnees = request.get_json(silent=True)

    if not isinstance(donnees, dict):
        return jsonify({
            "erreur": traduire("Données invalides.")
        }), 400

    nouveau_statut = donnees.get("statut")

    if nouveau_statut not in STATUTS:
        return jsonify({
            "erreur": traduire("Statut invalide.")
        }), 400

    connexion_db = obtenir_connexion()
    try:
        curseur = connexion_db.execute("""
            UPDATE tickets
            SET statut = ?
            WHERE id = ?
        """, (nouveau_statut, ticket_id))

        connexion_db.commit()

        if curseur.rowcount == 0:
            return jsonify({
                "erreur": traduire("Ticket introuvable.")
            }), 404

        ticket = connexion_db.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,)
        ).fetchone()

        resultat = dict(ticket)
    finally:
        connexion_db.close()

    return jsonify(resultat), 200


# =========================================================
# STATISTIQUES
# =========================================================

@app.route("/api/statistiques")
@admin_requis
def statistiques():
    connexion_db = obtenir_connexion()
    try:
        total = connexion_db.execute(
            "SELECT COUNT(*) AS total FROM tickets"
        ).fetchone()["total"]

        statuts = connexion_db.execute("""
            SELECT statut, COUNT(*) AS nombre
            FROM tickets
            GROUP BY statut
        """).fetchall()

        categories = connexion_db.execute("""
            SELECT categorie, COUNT(*) AS nombre
            FROM tickets
            GROUP BY categorie
        """).fetchall()
    finally:
        connexion_db.close()

    return jsonify({
        "total": total,
        "statuts": [dict(ligne) for ligne in statuts],
        "categories": [dict(ligne) for ligne in categories]
    })


# =========================================================
# GESTION DES ADMINISTRATEURS
# =========================================================

@app.route("/api/admins", methods=["GET"])
@super_admin_requis
def obtenir_admins():
    connexion_db = obtenir_connexion()
    try:
        admins = connexion_db.execute("""
            SELECT id, identifiant
            FROM utilisateurs
            WHERE role = 'admin'
            ORDER BY identifiant
        """).fetchall()
    finally:
        connexion_db.close()

    return jsonify([dict(admin) for admin in admins]), 200


@app.route("/api/admins", methods=["POST"])
@super_admin_requis
def creer_admin():
    donnees = request.get_json(silent=True)

    if not isinstance(donnees, dict):
        return jsonify({
            "erreur": traduire("Données JSON invalides.")
        }), 400

    identifiant = donnees.get("identifiant")
    mot_de_passe = donnees.get("mot_de_passe")

    if not isinstance(identifiant, str) or not identifiant.strip():
        return jsonify({
            "erreur": traduire("Identifiant obligatoire.")
        }), 400

    identifiant = identifiant.strip()

    if len(identifiant) > 50:
        return jsonify({
            "erreur": traduire("Identifiant trop long.")
        }), 400

    if not isinstance(mot_de_passe, str) or len(mot_de_passe) < 10:
        return jsonify({
            "erreur": traduire(
                "Le mot de passe doit contenir au moins 10 caractères."
            )
        }), 400

    connexion_db = obtenir_connexion()
    try:
        connexion_db.execute("""
            INSERT INTO utilisateurs
            (identifiant, mot_de_passe, role)
            VALUES (?, ?, 'admin')
        """, (
            identifiant,
            generate_password_hash(mot_de_passe)
        ))

        connexion_db.commit()

    except mysql.connector.IntegrityError:
        connexion_db.rollback()
        return jsonify({
            "erreur": traduire("Cet identifiant existe déjà.")
        }), 400

    finally:
        connexion_db.close()

    return jsonify({
        "message": traduire("Administrateur créé.")
    }), 201


# =========================================================
# MODIFICATION DU MOT DE PASSE ADMIN
# =========================================================

@app.route("/api/mon-compte/mot-de-passe", methods=["POST"])
@admin_requis
def changer_mot_de_passe():
    donnees = request.get_json(silent=True)

    if not isinstance(donnees, dict):
        return jsonify({
            "erreur": traduire("Données invalides.")
        }), 400

    ancien = donnees.get("ancien_mot_de_passe")
    nouveau = donnees.get("nouveau_mot_de_passe")
    confirmation = donnees.get("confirmation")

    if not all(isinstance(valeur, str) for valeur in (
        ancien, nouveau, confirmation
    )):
        return jsonify({
            "erreur": traduire("Tous les champs sont obligatoires.")
        }), 400

    if len(nouveau) < 10:
        return jsonify({
            "erreur": traduire(
                "Le nouveau mot de passe doit contenir au moins 10 caractères."
            )
        }), 400

    if nouveau != confirmation:
        return jsonify({
            "erreur": traduire(
                "Les nouveaux mots de passe ne correspondent pas."
            )
        }), 400

    connexion_db = obtenir_connexion()
    try:
        utilisateur = connexion_db.execute("""
            SELECT mot_de_passe
            FROM utilisateurs
            WHERE id = ?
        """, (session["utilisateur_id"],)).fetchone()

        if not utilisateur or not check_password_hash(
            utilisateur["mot_de_passe"], ancien
        ):
            return jsonify({
                "erreur": traduire("L'ancien mot de passe est incorrect.")
            }), 400

        connexion_db.execute("""
            UPDATE utilisateurs
            SET mot_de_passe = ?
            WHERE id = ?
        """, (
            generate_password_hash(nouveau),
            session["utilisateur_id"]
        ))

        connexion_db.commit()

    finally:
        connexion_db.close()

    return jsonify({
        "message": traduire("Votre mot de passe a été modifié.")
    }), 200


# =========================================================
# SUPPRESSION D'UN ADMINISTRATEUR
# =========================================================

@app.route("/api/admins/<int:admin_id>", methods=["DELETE"])
@super_admin_requis
def supprimer_admin(admin_id):
    if admin_id == session["utilisateur_id"]:
        return jsonify({
            "erreur": traduire(
                "Vous ne pouvez pas supprimer votre propre compte."
            )
        }), 403

    connexion_db = obtenir_connexion()
    try:
        administrateur = connexion_db.execute("""
            SELECT id, role
            FROM utilisateurs
            WHERE id = ?
        """, (admin_id,)).fetchone()

        if not administrateur:
            return jsonify({
                "erreur": traduire("Administrateur introuvable.")
            }), 404

        if administrateur["role"] != "admin":
            return jsonify({
                "erreur": traduire(
                    "Seuls les administrateurs secondaires peuvent être supprimés."
                )
            }), 403

        curseur = connexion_db.execute("""
            DELETE FROM utilisateurs
            WHERE id = ? AND role = 'admin'
        """, (admin_id,))

        connexion_db.commit()

        if curseur.rowcount == 0:
            return jsonify({
                "erreur": traduire("La suppression a échoué.")
            }), 404

    finally:
        connexion_db.close()

    return jsonify({
        "message": traduire(
            "Le compte administrateur a été supprimé."
        )
    }), 200


# =========================================================
# LANCEMENT
# =========================================================

if __name__ == "__main__":
    print("STC démarre sur http://127.0.0.1:5000", flush=True)

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=os.environ.get("FLASK_DEBUG", "0") == "1",
        use_reloader=False
    )