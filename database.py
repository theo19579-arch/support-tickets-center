
import os
import mysql.connector


# =========================================================
# ADAPTATION DES RESULTATS MYSQL
# =========================================================

class Ligne(dict):
    """Permet d'accéder aux résultats par nom ou par indice."""

    def __getitem__(self, cle):
        if isinstance(cle, int):
            return list(self.values())[cle]
        return super().__getitem__(cle)


class Curseur:
    def __init__(self, curseur):
        self.curseur = curseur

    @property
    def rowcount(self):
        return self.curseur.rowcount

    @property
    def lastrowid(self):
        return self.curseur.lastrowid

    def fetchone(self):
        ligne = self.curseur.fetchone()
        return Ligne(ligne) if ligne is not None else None

    def fetchall(self):
        return [
            Ligne(ligne)
            for ligne in self.curseur.fetchall()
        ]


# =========================================================
# CONNEXION A MYSQL
# =========================================================

class Connexion:
    def __init__(self):
        self.connexion = mysql.connector.connect(
            host=os.environ.get("MYSQL_HOST", "localhost"),
            port=int(os.environ.get("MYSQL_PORT", "3306")),
            user=os.environ.get("MYSQL_USER", "ticket_app"),
            password=os.environ.get("MYSQL_PASSWORD", ""),
            database=os.environ.get(
                "MYSQL_DATABASE",
                "gestion_tickets"
            ),
            charset="utf8mb4"
        )

    def execute(self, requete, parametres=()):
        curseur = self.connexion.cursor(dictionary=True)

        # Adaptation des paramètres SQL
        requete = requete.replace("?", "%s")

        curseur.execute(requete, parametres)

        return Curseur(curseur)

    def commit(self):
        self.connexion.commit()

    def rollback(self):
        self.connexion.rollback()

    def close(self):
        self.connexion.close()


def obtenir_connexion():
    return Connexion()


# =========================================================
# CREATION ET MISE A JOUR DES TABLES
# =========================================================

def creer_tables():
    connexion = obtenir_connexion()

    try:
        # -------------------------------------------------
        # TABLE UTILISATEURS
        # -------------------------------------------------

        connexion.execute("""
            CREATE TABLE IF NOT EXISTS utilisateurs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                identifiant VARCHAR(100) UNIQUE NOT NULL,
                mot_de_passe VARCHAR(255) NOT NULL,
                role ENUM(
                    'super_admin',
                    'admin',
                    'utilisateur'
                ) NOT NULL,
                email VARCHAR(254) UNIQUE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)

        # Vérifier les colonnes existantes
        colonnes_utilisateurs = connexion.execute(
            "SHOW COLUMNS FROM utilisateurs"
        ).fetchall()

        noms_colonnes = [
            colonne["Field"]
            for colonne in colonnes_utilisateurs
        ]

        if "email" not in noms_colonnes:
            connexion.execute("""
                ALTER TABLE utilisateurs
                ADD COLUMN email VARCHAR(254) UNIQUE
            """)

        # Autoriser les trois rôles
        connexion.execute("""
            ALTER TABLE utilisateurs
            MODIFY COLUMN role ENUM(
                'super_admin',
                'admin',
                'utilisateur'
            ) NOT NULL
        """)

        # -------------------------------------------------
        # TABLE TICKETS
        # -------------------------------------------------

        connexion.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INT AUTO_INCREMENT PRIMARY KEY,
                titre VARCHAR(100) NOT NULL,
                description TEXT NOT NULL,
                categorie VARCHAR(100) NOT NULL,
                priorite VARCHAR(20) NOT NULL,
                email VARCHAR(254),
                statut VARCHAR(20) NOT NULL DEFAULT 'ouvert',
                date_creation VARCHAR(30) NOT NULL,
                utilisateur_id INT NULL
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)

        # Vérifier les colonnes de la table tickets
        colonnes_tickets = connexion.execute(
            "SHOW COLUMNS FROM tickets"
        ).fetchall()

        noms_colonnes_tickets = [
            colonne["Field"]
            for colonne in colonnes_tickets
        ]

        # Ajouter utilisateur_id si nécessaire
        if "utilisateur_id" not in noms_colonnes_tickets:
            connexion.execute("""
                ALTER TABLE tickets
                ADD COLUMN utilisateur_id INT NULL
            """)

        # -------------------------------------------------
        # INDEX DES TICKETS UTILISATEUR
        # -------------------------------------------------

        index_existants = connexion.execute(
            "SHOW INDEX FROM tickets"
        ).fetchall()

        index_present = any(
            index["Key_name"] == "idx_tickets_utilisateur_id"
            for index in index_existants
        )

        if not index_present:
            connexion.execute("""
                CREATE INDEX idx_tickets_utilisateur_id
                ON tickets(utilisateur_id)
            """)

        # -------------------------------------------------
        # TABLE REINITIALISATION MOT DE PASSE
        # -------------------------------------------------

        connexion.execute("""
            CREATE TABLE IF NOT EXISTS reinitialisations_mot_de_passe (
                id INT AUTO_INCREMENT PRIMARY KEY,
                utilisateur_id INT NOT NULL,
                jeton_hash CHAR(64) NOT NULL UNIQUE,
                date_expiration DATETIME NOT NULL,
                utilise BOOLEAN NOT NULL DEFAULT FALSE,
                FOREIGN KEY (utilisateur_id)
                    REFERENCES utilisateurs(id)
                    ON DELETE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)

        connexion.commit()

        print(
            "Base de données STC vérifiée et prête.",
            flush=True
        )

    except Exception:
        connexion.rollback()
        raise

    finally:
        connexion.close()
