# Gestion des tickets informatiques - Lycée

## Présentation du projet

Cette application web permet aux élèves et au personnel d'un lycée de signaler des problèmes informatiques afin de faciliter leur prise en charge par les administrateurs.

Elle permet de centraliser les demandes d'assistance informatique, de suivre leur évolution et de gérer les comptes administrateurs.

## Technologies utilisées

- **HTML5** : structure des pages web.
- **CSS3** : mise en forme et interface utilisateur.
- **JavaScript** : interactions et communication avec le serveur.
- **Python** : langage utilisé pour le backend.
- **Flask** : framework web Python.
- **SQLite** : gestion et stockage des données.
- **Werkzeug** : sécurisation des mots de passe.

## Fonctionnalités

### Utilisateurs

- Création d'un ticket sans avoir besoin de créer un compte.
- Saisie d'un titre et d'une description.
- Sélection d'une catégorie :
  - Poste informatique
  - Réseau
  - Logiciel
- Choix d'un niveau de priorité :
  - Basse
  - Normale
  - Haute

### Administrateurs

- Connexion sécurisée.
- Consultation de tous les tickets.
- Modification du statut des tickets.
- Filtrage par statut et priorité.
- Recherche de tickets par mots-clés.
- Tri des tickets selon leur priorité.
- Consultation des statistiques par statut et catégorie.
- Modification de leur propre mot de passe.

### Super-administrateur

En plus des fonctionnalités administrateur, le super-administrateur peut :

- Créer des comptes administrateurs secondaires.
- Consulter la liste des administrateurs.
- Supprimer des comptes administrateurs secondaires.

## Statuts des tickets

Chaque ticket possède un statut permettant de suivre son traitement :

| Statut | Signification |
|---|---|
| Ouvert | Le ticket vient d'être créé. |
| En cours | Le problème est en cours de traitement. |
| Résolu | Le problème a été réglé. |

## Architecture du projet

```text
projet/
│
├── app.py                  # Application Flask et routes
├── database.py             # Connexion et création des tables SQLite
├── database.db             # Base de données
│
├── templates/
│   ├── index.html           # Formulaire public de création
│   ├── connexion.html       # Page de connexion
│   ├── initialiser.html     # Création du premier super-administrateur
│   └── admin.html           # Interface d'administration
│
├── static/
│   ├── style.css            # Feuille de style
│   └── admin.js              # JavaScript de l'administration
│
└── README.md                # Documentation du projet
```

## Installation

### 1. Prérequis

Il faut disposer de :

- Python 3 installé.
- pip installé.
- Un navigateur web.
- DB Browser for SQLite (facultatif, pour consulter la base de données).

### 2. Installer les dépendances

Ouvrir un terminal dans le dossier du projet et exécuter :

```bash
pip install flask werkzeug
```

### 3. Configurer la clé secrète

Avant de lancer l'application, définir une clé secrète.

Sous Windows PowerShell :

```powershell
$env:SECRET_KEY = "une-cle-secrete-longue-et-aleatoire"
```

Sous Linux ou macOS :

```bash
export SECRET_KEY="une-cle-secrete-longue-et-aleatoire"
```

### 4. Lancer l'application

Exécuter :

```bash
python app.py
```

L'application est ensuite accessible à l'adresse :

http://127.0.0.1:5000

### 5. Initialiser le super-administrateur

Lors du premier lancement, accéder à :

http://127.0.0.1:5000/initialiser

Créer le compte du super-administrateur.

Cette étape n'est plus disponible lorsqu'un super-administrateur existe déjà dans la base de données.

## Base de données

L'application utilise SQLite pour conserver les informations même après l'arrêt du serveur.

Le fichier `database.db` contient deux tables principales :

### Table `tickets`

| Champ | Description |
|---|---|
| id | Identifiant unique du ticket |
| titre | Titre du problème |
| description | Description détaillée |
| categorie | Catégorie du problème |
| priorite | Niveau de priorité |
| statut | État actuel du ticket |
| date_creation | Date de création |

### Table `utilisateurs`

| Champ | Description |
|---|---|
| id | Identifiant unique du compte |
| identifiant | Nom de connexion |
| mot_de_passe | Mot de passe haché |
| role | Rôle du compte |

Les rôles disponibles sont `super_admin` et `admin`.

Les mots de passe ne sont pas enregistrés en clair.

## Sécurité

Plusieurs mesures de sécurité sont mises en place :

- Hachage des mots de passe.
- Vérification des droits selon le rôle.
- Protection des requêtes contre les attaques CSRF.
- Validation des données côté serveur.
- Requêtes SQL paramétrées.
- Accès aux fonctions d'administration réservé aux comptes autorisés.

## Consultation de la base de données

Pour consulter les données enregistrées :

1. Installer DB Browser for SQLite.
2. Ouvrir le fichier `database.db`.
3. Cliquer sur « Parcourir les données ».
4. Choisir la table `tickets` ou `utilisateurs`.

## Objectif du projet

Ce projet a pour objectif de proposer une solution simple et centralisée de gestion des incidents informatiques au sein d'un établissement scolaire.

Il permet d'améliorer le suivi des demandes, de faciliter le travail des administrateurs et de conserver un historique des incidents dans une base de données persistante.

---

**Projet scolaire – Gestion des incidents informatiques**

