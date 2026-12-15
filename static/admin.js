/* =========================================================
   TRADUCTIONS
========================================================= */

const LANGUE = window.STC_LANGUE || "fr";

const TRADUCTIONS_JS = window.STC_TRADUCTIONS || {
    fr: {
        admin_subtitle: "Espace administrateur · Gestion des incidents",
        language: "Langue",
        logout: "Déconnexion",
        ticket_management: "Gestion des tickets",
        create_ticket: "Créer un ticket",
        statistics: "Statistiques",
        my_account: "Mon compte",
        search_ticket: "Rechercher un ticket...",
        filter_status: "Filtrer par statut",
        all: "Tous",
        open: "Ouverts",
        in_progress: "En cours",
        resolved: "Résolus",
        filter_priority: "Filtrer par priorité",
        all_feminine: "Toutes",
        low: "Basse",
        normal: "Normale",
        high: "Haute",
        sort_priority: "Trier par priorité",
        default_order: "Ordre par défaut",
        high_to_low: "Haute à basse",
        low_to_high: "Basse à haute",
        title: "Titre",
        category: "Catégorie",
        priority: "Priorité",
        status: "Statut",
        date: "Date",
        edit: "Modifier",
        no_tickets: "Aucun ticket enregistré.",
        no_results: "Aucun résultat.",
        ticket_statistics: "Statistiques des tickets",
        total_tickets: "Nombre total de tickets :",
        tickets_by_status: "Tickets par statut",
        tickets_by_category: "Tickets par catégorie",
        username: "Identifiant :",
        role: "Rôle :",
        change_password: "Changer mon mot de passe",
        current_password: "Ancien mot de passe",
        new_password: "Nouveau mot de passe",
        confirm_new_password: "Confirmer le nouveau mot de passe",
        change_my_password: "Modifier mon mot de passe",
        administrator_management: "Gestion des administrateurs",
        create_administrator: "Créer un administrateur",
        password: "Mot de passe",
        create_account: "Créer le compte",
        secondary_administrators: "Administrateurs secondaires",
        no_secondary_admin: "Aucun administrateur secondaire enregistré.",
        close_window: "Fermer la fenêtre",
        problem_title: "Titre du problème",
        email_address: "Adresse e-mail",
        description: "Description",
        computer: "Poste informatique",
        network: "Réseau",
        software: "Logiciel",
        printer: "Imprimante",
        email_system: "Messagerie",
        telephony: "Téléphonie",
        peripherals: "Périphériques",
        it_security: "Sécurité informatique",
        accounts_access: "Comptes et accès",
        server: "Serveur",
        backup: "Sauvegarde",
        other: "Autre",
        cancel: "Annuler",
        ticket_details: "Détails du ticket",
        number: "Numéro :",
        creation_date: "Date de création :",
        footer: "STC — Support Ticket Center · Votre support informatique, simplifié.",
        not_provided: "Non renseignée",
        ticket_number: "Afficher les détails du ticket",
        modified_status: "Statut modifié.",
        ticket_created: "Ticket créé avec succès !",
        delete: "Supprimer",
        confirm_delete_start: "Voulez-vous vraiment supprimer le compte de",
        confirm_delete_end: "? Cette action est définitive.",
        no_data: "Aucune donnée",
        role_admin: "Administrateur",
        role_super_admin: "Super-administrateur",
        request_error: "Réponse inattendue du serveur (HTTP ",
        http_error: "Erreur HTTP : "
    },

    en: {
        admin_subtitle: "Administrator area · Incident management",
        language: "Language",
        logout: "Log out",
        ticket_management: "Ticket management",
        create_ticket: "Create a ticket",
        statistics: "Statistics",
        my_account: "My account",
        search_ticket: "Search for a ticket...",
        filter_status: "Filter by status",
        all: "All",
        open: "Open",
        in_progress: "In progress",
        resolved: "Resolved",
        filter_priority: "Filter by priority",
        all_feminine: "All",
        low: "Low",
        normal: "Normal",
        high: "High",
        sort_priority: "Sort by priority",
        default_order: "Default order",
        high_to_low: "High to low",
        low_to_high: "Low to high",
        title: "Title",
        category: "Category",
        priority: "Priority",
        status: "Status",
        date: "Date",
        edit: "Edit",
        no_tickets: "No tickets have been registered.",
        no_results: "No results found.",
        ticket_statistics: "Ticket statistics",
        total_tickets: "Total number of tickets:",
        tickets_by_status: "Tickets by status",
        tickets_by_category: "Tickets by category",
        username: "Username:",
        role: "Role:",
        change_password: "Change my password",
        current_password: "Current password",
        new_password: "New password",
        confirm_new_password: "Confirm new password",
        change_my_password: "Change my password",
        administrator_management: "Administrator management",
        create_administrator: "Create an administrator",
        password: "Password",
        create_account: "Create account",
        secondary_administrators: "Secondary administrators",
        no_secondary_admin: "No secondary administrators registered.",
        close_window: "Close window",
        problem_title: "Problem title",
        email_address: "Email address",
        description: "Description",
        computer: "Computer workstation",
        network: "Network",
        software: "Software",
        printer: "Printer",
        email_system: "Email system",
        telephony: "Telephony",
        peripherals: "Peripherals",
        it_security: "IT security",
        accounts_access: "Accounts and access",
        server: "Server",
        backup: "Backup",
        other: "Other",
        cancel: "Cancel",
        ticket_details: "Ticket details",
        number: "Number:",
        creation_date: "Creation date:",
        footer: "STC — Support Ticket Center · Your IT support, simplified.",
        not_provided: "Not provided",
        ticket_number: "Show ticket details",
        modified_status: "Status updated.",
        ticket_created: "Ticket created successfully!",
        delete: "Delete",
        confirm_delete_start: "Are you sure you want to delete the account of",
        confirm_delete_end: "? This action is permanent.",
        no_data: "No data",
        role_admin: "Administrator",
        role_super_admin: "Super administrator",
        request_error: "Unexpected server response (HTTP ",
        http_error: "HTTP error: "
    },

    es: {
        admin_subtitle: "Área de administración · Gestión de incidencias",
        language: "Idioma",
        logout: "Cerrar sesión",
        ticket_management: "Gestión de tickets",
        create_ticket: "Crear un ticket",
        statistics: "Estadísticas",
        my_account: "Mi cuenta",
        search_ticket: "Buscar un ticket...",
        filter_status: "Filtrar por estado",
        all: "Todos",
        open: "Abiertos",
        in_progress: "En curso",
        resolved: "Resueltos",
        filter_priority: "Filtrar por prioridad",
        all_feminine: "Todas",
        low: "Baja",
        normal: "Normal",
        high: "Alta",
        sort_priority: "Ordenar por prioridad",
        default_order: "Orden predeterminado",
        high_to_low: "De alta a baja",
        low_to_high: "De baja a alta",
        title: "Título",
        category: "Categoría",
        priority: "Prioridad",
        status: "Estado",
        date: "Fecha",
        edit: "Modificar",
        no_tickets: "No hay tickets registrados.",
        no_results: "No se encontraron resultados.",
        ticket_statistics: "Estadísticas de tickets",
        total_tickets: "Número total de tickets:",
        tickets_by_status: "Tickets por estado",
        tickets_by_category: "Tickets por categoría",
        username: "Nombre de usuario:",
        role: "Rol:",
        change_password: "Cambiar mi contraseña",
        current_password: "Contraseña actual",
        new_password: "Nueva contraseña",
        confirm_new_password: "Confirmar nueva contraseña",
        change_my_password: "Cambiar mi contraseña",
        administrator_management: "Gestión de administradores",
        create_administrator: "Crear un administrador",
        password: "Contraseña",
        create_account: "Crear cuenta",
        secondary_administrators: "Administradores secundarios",
        no_secondary_admin: "No hay administradores secundarios registrados.",
        close_window: "Cerrar ventana",
        problem_title: "Título del problema",
        email_address: "Correo electrónico",
        description: "Descripción",
        computer: "Equipo informático",
        network: "Red",
        software: "Software",
        printer: "Impresora",
        email_system: "Correo electrónico",
        telephony: "Telefonía",
        peripherals: "Periféricos",
        it_security: "Seguridad informática",
        accounts_access: "Cuentas y accesos",
        server: "Servidor",
        backup: "Copia de seguridad",
        other: "Otro",
        cancel: "Cancelar",
        ticket_details: "Detalles del ticket",
        number: "Número:",
        creation_date: "Fecha de creación:",
        footer: "STC — Support Ticket Center · Tu soporte informático, simplificado.",
        not_provided: "No indicado",
        ticket_number: "Mostrar los detalles del ticket",
        modified_status: "Estado actualizado.",
        ticket_created: "¡Ticket creado correctamente!",
        delete: "Eliminar",
        confirm_delete_start: "¿Seguro que quieres eliminar la cuenta de",
        confirm_delete_end: "? Esta acción es permanente.",
        no_data: "Sin datos",
        role_admin: "Administrador",
        role_super_admin: "Superadministrador",
        request_error: "Respuesta inesperada del servidor (HTTP ",
        http_error: "Error HTTP: "
    }
};

function t(cle) {
    return TRADUCTIONS_JS[LANGUE]?.[cle]
        || TRADUCTIONS_JS.fr?.[cle]
        || cle;
}


/* =========================================================
   APPLICATION DES TRADUCTIONS HTML
========================================================= */

function appliquerTraductions() {
    document.documentElement.lang = LANGUE;

    document.querySelectorAll("[data-i18n]").forEach(element => {
        const cle = element.dataset.i18n;

        if (cle) {
            element.textContent = t(cle);
        }
    });

    document.querySelectorAll("[data-i18n-placeholder]").forEach(element => {
        element.placeholder = t(element.dataset.i18nPlaceholder);
    });

    document.querySelectorAll("[data-i18n-aria-label]").forEach(element => {
        element.setAttribute(
            "aria-label",
            t(element.dataset.i18nAriaLabel)
        );
    });
}

appliquerTraductions();


/* =========================================================
   TRADUCTION DES VALEURS DYNAMIQUES
========================================================= */

const TRADUCTIONS_STATUTS = {
    "ouvert": {
        fr: "Ouvert",
        en: "Open",
        es: "Abierto"
    },
    "en cours": {
        fr: "En cours",
        en: "In progress",
        es: "En curso"
    },
    "résolu": {
        fr: "Résolu",
        en: "Resolved",
        es: "Resuelto"
    }
};

const TRADUCTIONS_PRIORITES = {
    "basse": {
        fr: "Basse",
        en: "Low",
        es: "Baja"
    },
    "normale": {
        fr: "Normale",
        en: "Normal",
        es: "Normal"
    },
    "haute": {
        fr: "Haute",
        en: "High",
        es: "Alta"
    }
};

const TRADUCTIONS_CATEGORIES = {
    "poste": "computer",
    "réseau": "network",
    "logiciel": "software",
    "imprimante": "printer",
    "messagerie": "email_system",
    "téléphonie": "telephony",
    "périphériques": "peripherals",
    "sécurité informatique": "it_security",
    "comptes et accès": "accounts_access",
    "serveur": "server",
    "sauvegarde": "backup",
    "autre": "other"
};

function traduireStatut(statut) {
    return TRADUCTIONS_STATUTS[statut]?.[LANGUE] || statut;
}

function traduirePriorite(priorite) {
    return TRADUCTIONS_PRIORITES[priorite]?.[LANGUE] || priorite;
}

function traduireCategorie(categorie) {
    const cle = TRADUCTIONS_CATEGORIES[categorie];

    return cle ? t(cle) : categorie;
}


/* =========================================================
   ÉLÉMENTS HTML
========================================================= */

const listeTickets = document.getElementById("listeTickets");
const message = document.getElementById("message");
const formulaire = document.getElementById("ticketForm");
const rechercheTicket = document.getElementById("rechercheTicket");

const boutonsOnglets = document.querySelectorAll(".onglet[data-onglet]");
const boutonsFiltres = document.querySelectorAll(".bouton-filtre");
const boutonsPriorite = document.querySelectorAll(".bouton-priorite");

const pages = {
    tickets: document.getElementById("pageTickets"),
    statistiques: document.getElementById("pageStatistiques"),
    compte: document.getElementById("pageCompte")
};


/* =========================================================
   FENÊTRE DES DÉTAILS DU TICKET
========================================================= */

const fenetreTicket = document.getElementById("fenetreTicket");
const boutonFermerTicket = document.getElementById("fermerTicket");

let dernierElementActif = null;

function ouvrirDetailsTicket(ticket) {
    if (!fenetreTicket) return;

    document.getElementById("detailId").textContent = ticket.id ?? "";
    document.getElementById("detailTitre").textContent = ticket.titre ?? "";

    const detailEmail = document.getElementById("detailEmail");

    if (detailEmail) {
        detailEmail.textContent = ticket.email || t("not_provided");
    }

    document.getElementById("detailDescription").textContent =
        ticket.description ?? "";

    document.getElementById("detailCategorie").textContent =
        traduireCategorie(ticket.categorie ?? "");

    document.getElementById("detailPriorite").textContent =
        traduirePriorite(ticket.priorite ?? "");

    document.getElementById("detailStatut").textContent =
        traduireStatut(ticket.statut ?? "");

    document.getElementById("detailDate").textContent =
        ticket.date_creation ?? "";

    dernierElementActif = document.activeElement;

    fenetreTicket.hidden = false;
    boutonFermerTicket?.focus();
}

function fermerDetailsTicket() {
    if (!fenetreTicket || fenetreTicket.hidden) return;

    fenetreTicket.hidden = true;
    dernierElementActif?.focus();
}

boutonFermerTicket?.addEventListener("click", fermerDetailsTicket);

fenetreTicket?.addEventListener("click", evenement => {
    if (evenement.target === fenetreTicket) {
        fermerDetailsTicket();
    }
});


/* =========================================================
   FENÊTRE DE CRÉATION D'UN TICKET
========================================================= */

const fenetreCreationTicket = document.getElementById(
    "fenetreCreationTicket"
);

const boutonOuvrirCreation = document.getElementById(
    "ouvrirCreationTicket"
);

const boutonFermerCreation = document.getElementById(
    "fermerCreationTicket"
);

const boutonAnnulerCreation = document.getElementById(
    "annulerCreationTicket"
);

let elementActifAvantCreation = null;

function ouvrirCreationTicket() {
    if (!fenetreCreationTicket) return;

    elementActifAvantCreation = document.activeElement;
    fenetreCreationTicket.hidden = false;

    document.getElementById("titre").focus();
}

function fermerCreationTicket() {
    if (!fenetreCreationTicket || fenetreCreationTicket.hidden) return;

    fenetreCreationTicket.hidden = true;
    elementActifAvantCreation?.focus();
}

boutonOuvrirCreation?.addEventListener("click", ouvrirCreationTicket);
boutonFermerCreation?.addEventListener("click", fermerCreationTicket);
boutonAnnulerCreation?.addEventListener("click", fermerCreationTicket);

fenetreCreationTicket?.addEventListener("click", evenement => {
    if (evenement.target === fenetreCreationTicket) {
        fermerCreationTicket();
    }
});

document.addEventListener("keydown", evenement => {
    if (evenement.key === "Escape") {
        fermerDetailsTicket();
        fermerCreationTicket();
    }
});


/* =========================================================
   VARIABLES
========================================================= */

let tousLesTickets = [];
let filtreStatut = "tous";
let filtrePriorite = "toutes";
let triPriorite = "aucun";

const csrfToken = document.querySelector(
    'input[name="csrf_token"]'
)?.value || "";


/* =========================================================
   REQUÊTES AU SERVEUR
========================================================= */

async function requete(url, options = {}) {
    const reponse = await fetch(url, {
        ...options,
        headers: {
            ...(options.headers || {}),
            "Content-Type": "application/json",
            "X-CSRF-Token": csrfToken
        }
    });

    const type = reponse.headers.get("content-type") || "";
    let resultat;

    if (type.includes("application/json")) {
        resultat = await reponse.json();
    } else {
        const texte = await reponse.text();

        throw new Error(
            t("request_error") +
            reponse.status + "). " +
            texte.substring(0, 250)
        );
    }

    if (!reponse.ok) {
        throw new Error(
            resultat.erreur ||
            Object.values(resultat.erreurs || {}).join(" ") ||
            t("http_error") + reponse.status
        );
    }

    return resultat;
}


/* =========================================================
   AFFICHAGE DES MESSAGES
========================================================= */

let minuteurMessage;

function afficherMessage(texte, erreur = false) {
    if (!message) return;

    clearTimeout(minuteurMessage);

    message.textContent = texte;
    message.style.color = erreur ? "#f87171" : "#4ade80";
    message.style.display = "block";

    minuteurMessage = setTimeout(() => {
        message.textContent = "";
        message.style.display = "none";
    }, 4000);
}


/* =========================================================
   NAVIGATION ENTRE LES ONGLETS
========================================================= */

function changerOnglet(nom) {
    boutonsOnglets.forEach(bouton => {
        bouton.classList.toggle(
            "actif",
            bouton.dataset.onglet === nom
        );
    });

    Object.entries(pages).forEach(([cle, page]) => {
        if (page) {
            page.hidden = cle !== nom;
        }
    });

    if (nom === "statistiques") {
        afficherStatistiques();
    }

    if (nom === "compte") {
        chargerAdmins();
    }
}

boutonsOnglets.forEach(bouton => {
    bouton.addEventListener("click", () => {
        changerOnglet(bouton.dataset.onglet);
    });
});


/* =========================================================
   CHARGEMENT DES TICKETS
========================================================= */

async function chargerTickets() {
    try {
        tousLesTickets = await requete("/api/tickets");

        afficherTickets();
        afficherStatistiques();

    } catch (erreur) {
        afficherMessage(erreur.message, true);
    }
}


/* =========================================================
   AFFICHAGE DES TICKETS
========================================================= */

function afficherTickets() {
    if (!listeTickets || !rechercheTicket) return;

    listeTickets.innerHTML = "";

    const motCle = rechercheTicket.value.trim().toLowerCase();

    let ticketsFiltres = tousLesTickets.filter(ticket => {
        const correspondStatut =
            filtreStatut === "tous" ||
            ticket.statut === filtreStatut;

        const correspondPriorite =
            filtrePriorite === "toutes" ||
            ticket.priorite === filtrePriorite;

        const contenu = [
            ticket.titre,
            ticket.email,
            ticket.description,
            ticket.categorie,
            ticket.priorite,
            ticket.statut,
            ticket.id
        ].join(" ").toLowerCase();

        return correspondStatut &&
            correspondPriorite &&
            contenu.includes(motCle);
    });

    const ordre = {
        haute: 3,
        normale: 2,
        basse: 1
    };

    if (triPriorite === "decroissant") {
        ticketsFiltres.sort(
            (a, b) => ordre[b.priorite] - ordre[a.priorite]
        );
    } else if (triPriorite === "croissant") {
        ticketsFiltres.sort(
            (a, b) => ordre[a.priorite] - ordre[b.priorite]
        );
    }

    ticketsFiltres.forEach(ticket => {
        const ligne = document.createElement("tr");

        ligne.classList.add("ticket-cliquable");
        ligne.tabIndex = 0;
        ligne.setAttribute("role", "button");

        ligne.setAttribute(
            "aria-label",
            t("ticket_number") + " " + ticket.id
        );

        ligne.addEventListener("click", () => {
            ouvrirDetailsTicket(ticket);
        });

        ligne.addEventListener("keydown", evenement => {
            if (
                evenement.target === ligne &&
                (evenement.key === "Enter" || evenement.key === " ")
            ) {
                evenement.preventDefault();
                ouvrirDetailsTicket(ticket);
            }
        });

        const valeurs = [
            ticket.id,
            ticket.titre,
            traduireCategorie(ticket.categorie)
        ];

        valeurs.forEach(valeur => {
            const cellule = document.createElement("td");
            cellule.textContent = valeur ?? "";
            ligne.appendChild(cellule);
        });

        /* PRIORITÉ */

        const cellulePriorite = document.createElement("td");
        const badgePriorite = document.createElement("span");

        badgePriorite.className = "priorite-" + ticket.priorite;
        badgePriorite.textContent = traduirePriorite(ticket.priorite);

        cellulePriorite.appendChild(badgePriorite);
        ligne.appendChild(cellulePriorite);

        /* STATUT */

        const celluleStatut = document.createElement("td");
        const badgeStatut = document.createElement("span");

        badgeStatut.className = "statut-" +
            ticket.statut.replace(" ", "-");

        badgeStatut.textContent = traduireStatut(ticket.statut);

        celluleStatut.appendChild(badgeStatut);
        ligne.appendChild(celluleStatut);

        /* DATE */

        const celluleDate = document.createElement("td");
        celluleDate.textContent = ticket.date_creation ?? "";
        ligne.appendChild(celluleDate);

        /* MODIFICATION DU STATUT */

        const celluleModification = document.createElement("td");
        const select = document.createElement("select");

        ["ouvert", "en cours", "résolu"].forEach(statut => {
            const option = document.createElement("option");

            option.value = statut;
            option.textContent = traduireStatut(statut);
            option.selected = statut === ticket.statut;

            select.appendChild(option);
        });

        select.addEventListener("click", evenement => {
            evenement.stopPropagation();
        });

        select.addEventListener("keydown", evenement => {
            evenement.stopPropagation();
        });

        select.addEventListener("change", async evenement => {
            evenement.stopPropagation();

            try {
                await requete("/api/tickets/" + ticket.id, {
                    method: "PATCH",
                    body: JSON.stringify({
                        statut: select.value
                    })
                });

                await chargerTickets();
                afficherMessage(t("modified_status"));

            } catch (erreur) {
                afficherMessage(erreur.message, true);
                await chargerTickets();
            }
        });

        celluleModification.appendChild(select);
        ligne.appendChild(celluleModification);

        listeTickets.appendChild(ligne);
    });

    const aucunTicket = document.getElementById("aucunTicket");

    const aucunResultat = document.getElementById(
        "aucunResultatRecherche"
    );

    if (aucunTicket) {
        aucunTicket.style.display =
            tousLesTickets.length === 0 ? "block" : "none";
    }

    if (aucunResultat) {
        aucunResultat.style.display =
            tousLesTickets.length > 0 &&
            ticketsFiltres.length === 0
                ? "block"
                : "none";
    }
}


/* =========================================================
   CRÉATION D'UN TICKET
========================================================= */

if (formulaire) {
    formulaire.addEventListener("submit", async evenement => {
        evenement.preventDefault();

        const donnees = {
            titre: document.getElementById("titre").value.trim(),
            email: document.getElementById("email").value.trim(),
            description: document.getElementById("description").value.trim(),
            categorie: document.getElementById("categorie").value,
            priorite: document.getElementById("priorite").value
        };

        try {
            await requete("/api/tickets", {
                method: "POST",
                body: JSON.stringify(donnees)
            });

            formulaire.reset();

            fermerCreationTicket();

            afficherMessage(t("ticket_created"));

            await chargerTickets();
            changerOnglet("tickets");

        } catch (erreur) {
            afficherMessage(erreur.message, true);
        }
    });
}


/* =========================================================
   FILTRE PAR STATUT
========================================================= */

boutonsFiltres.forEach(bouton => {
    bouton.addEventListener("click", () => {
        filtreStatut = bouton.dataset.statut;

        boutonsFiltres.forEach(element => {
            element.classList.toggle("actif", element === bouton);
        });

        afficherTickets();
    });
});


/* =========================================================
   FILTRE PAR PRIORITÉ
========================================================= */

boutonsPriorite.forEach(bouton => {
    bouton.addEventListener("click", () => {
        filtrePriorite = bouton.dataset.priorite;

        boutonsPriorite.forEach(element => {
            element.classList.toggle("actif", element === bouton);
        });

        afficherTickets();
    });
});


/* =========================================================
   RECHERCHE
========================================================= */

if (rechercheTicket) {
    rechercheTicket.addEventListener("input", afficherTickets);
}


/* =========================================================
   TRI PAR PRIORITÉ
========================================================= */

const tri = document.getElementById("triPriorite");

if (tri) {
    tri.addEventListener("change", () => {
        triPriorite = tri.value;
        afficherTickets();
    });
}


/* =========================================================
   CRÉATION D'UN ADMINISTRATEUR
========================================================= */

const formulaireAdmin = document.getElementById("adminForm");

if (formulaireAdmin) {
    formulaireAdmin.addEventListener("submit", async evenement => {
        evenement.preventDefault();

        const identifiant =
            document.getElementById("nouvelIdentifiant").value.trim();

        const motDePasse =
            document.getElementById("nouveauMotDePasse").value;

        try {
            const resultat = await requete("/api/admins", {
                method: "POST",
                body: JSON.stringify({
                    identifiant: identifiant,
                    mot_de_passe: motDePasse
                })
            });

            formulaireAdmin.reset();

            afficherMessage(resultat.message);
            await chargerAdmins();

        } catch (erreur) {
            afficherMessage(erreur.message, true);
        }
    });
}


/* =========================================================
   CHANGEMENT DU MOT DE PASSE
========================================================= */

const formulaireMotDePasse = document.getElementById(
    "motDePasseForm"
);

if (formulaireMotDePasse) {
    formulaireMotDePasse.addEventListener(
        "submit",
        async evenement => {
            evenement.preventDefault();

            try {
                const resultat = await requete(
                    "/api/mon-compte/mot-de-passe",
                    {
                        method: "POST",
                        body: JSON.stringify({
                            ancien_mot_de_passe:
                                document.getElementById(
                                    "ancienMotDePasse"
                                ).value,

                            nouveau_mot_de_passe:
                                document.getElementById(
                                    "nouveauMotDePassePersonnel"
                                ).value,

                            confirmation:
                                document.getElementById(
                                    "confirmationMotDePasse"
                                ).value
                        })
                    }
                );

                formulaireMotDePasse.reset();
                afficherMessage(resultat.message);

            } catch (erreur) {
                afficherMessage(erreur.message, true);
            }
        }
    );
}


/* =========================================================
   LISTE ET SUPPRESSION DES ADMINISTRATEURS
========================================================= */

async function chargerAdmins() {
    const liste = document.getElementById("listeAdmins");

    if (!liste) return;

    try {
        const admins = await requete("/api/admins");

        liste.innerHTML = "";

        const aucunAdmin = document.getElementById("aucunAdmin");

        if (aucunAdmin) {
            aucunAdmin.style.display =
                admins.length === 0 ? "block" : "none";
        }

        admins.forEach(admin => {
            const ligne = document.createElement("div");
            ligne.className = "admin-ligne";

            const identifiant = document.createElement("span");
            identifiant.textContent = admin.identifiant;

            const bouton = document.createElement("button");
            bouton.type = "button";
            bouton.textContent = t("delete");
            bouton.className = "bouton-supprimer";

            bouton.addEventListener("click", async () => {
                const confirmation = window.confirm(
                    t("confirm_delete_start") + " " +
                    admin.identifiant + " " +
                    t("confirm_delete_end")
                );

                if (!confirmation) return;

                try {
                    const resultat = await requete(
                        "/api/admins/" + admin.id,
                        {
                            method: "DELETE"
                        }
                    );

                    afficherMessage(resultat.message);
                    await chargerAdmins();

                } catch (erreur) {
                    afficherMessage(erreur.message, true);
                }
            });

            ligne.append(identifiant, bouton);
            liste.appendChild(ligne);
        });

    } catch (erreur) {
        afficherMessage(erreur.message, true);
    }
}


/* =========================================================
   STATISTIQUES
========================================================= */

async function afficherStatistiques() {
    try {
        const donnees = await requete("/api/statistiques");

        const totalTickets = document.getElementById("totalTickets");

        const zoneStatuts = document.getElementById(
            "statistiquesStatut"
        );

        const zoneCategories = document.getElementById(
            "statistiquesCategorie"
        );

        if (!totalTickets || !zoneStatuts || !zoneCategories) return;

        totalTickets.textContent = donnees.total;

        zoneStatuts.innerHTML = "";
        zoneCategories.innerHTML = "";

        function creerCarte(nom, nombre, classe) {
            const pourcentage = donnees.total === 0
                ? 0
                : Math.round(nombre / donnees.total * 100);

            const carte = document.createElement("div");
            carte.className = "stat-carte " + classe;

            const titre = document.createElement("p");
            titre.textContent = nom;

            const valeur = document.createElement("strong");
            valeur.textContent = nombre;

            const barre = document.createElement("div");
            barre.className = "stat-barre";

            const progression = document.createElement("span");
            progression.style.width = pourcentage + "%";

            const texte = document.createElement("p");
            texte.textContent = pourcentage + " %";

            barre.appendChild(progression);
            carte.append(titre, valeur, barre, texte);

            return carte;
        }

        /* STATISTIQUES PAR STATUT */

        const nomsStatuts = [
            "ouvert",
            "en cours",
            "résolu"
        ];

        nomsStatuts.forEach(cle => {
            const ligne = donnees.statuts.find(
                item => item.statut === cle
            );

            zoneStatuts.appendChild(
                creerCarte(
                    traduireStatut(cle),
                    ligne ? ligne.nombre : 0,
                    "statut"
                )
            );
        });

        /* STATISTIQUES PAR CATÉGORIE */

        const nomsCategories = [
            "poste",
            "réseau",
            "logiciel",
            "imprimante",
            "messagerie",
            "téléphonie",
            "périphériques",
            "sécurité informatique",
            "comptes et accès",
            "serveur",
            "sauvegarde",
            "autre"
        ];

        nomsCategories.forEach(cle => {
            const ligne = donnees.categories.find(
                item => item.categorie === cle
            );

            zoneCategories.appendChild(
                creerCarte(
                    traduireCategorie(cle),
                    ligne ? ligne.nombre : 0,
                    "categorie"
                )
            );
        });

    } catch (erreur) {
        afficherMessage(erreur.message, true);
    }
}


/* =========================================================
   DÉMARRAGE
========================================================= */

chargerTickets();
