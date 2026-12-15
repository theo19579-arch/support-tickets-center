const formulaire = document.getElementById("ticketForm");
const message = document.getElementById("message");

formulaire.addEventListener("submit", async function (evenement) {
    evenement.preventDefault();

    const donnees = {
        titre: document.getElementById("titre").value,
        description: document.getElementById("description").value,
        categorie: document.getElementById("categorie").value,
        priorite: document.getElementById("priorite").value
    };

    const token = document.querySelector('meta[name="csrf-token"]').content;

    try {
        const reponse = await fetch("/api/tickets", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRF-Token": token
            },
            body: JSON.stringify(donnees)
        });

        const resultat = await reponse.json();

        if (!reponse.ok) {
            if (resultat.erreurs) {
                message.textContent =
                    Object.values(resultat.erreurs).join(" ");
            } else {
                message.textContent =
                    resultat.erreur || "Erreur lors de la création.";
            }

            message.style.color = "#f87171";
            return;
        }

        message.textContent = "Ticket créé avec succès !";
        message.style.color = "#4ade80";

        formulaire.reset();

    } catch (erreur) {
        message.textContent = "Erreur de connexion au serveur.";
        message.style.color = "#f87171";
        console.error(erreur);
    }
});
