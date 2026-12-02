from api import chercher_livre
from donnees import ajouter_livre, verifier_disponibilite, charger
def menu():2

    while True:
        print("\n===== BIBLIOTHEQUE =====")
        print("1. Chercher un livre")
        print("2. Ajouter un livre")
        print("3. Afficher les livres disponibles")
        print("4. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            titre = input("Titre du livre : ")

            resultats = chercher_livre(titre)

            if resultats:
                for livre in resultats:
                    print(livre.get("title", "Sans titre"))
            else:
                print("Aucun résultat sur Internet.")

            quantite = verifier_disponibilite(titre)

            if quantite > 0:
                print("Disponible dans notre bibliotheque")
                print("Quantite :", quantite)
            else:
                print("Non disponible dans notre bibliotheque")

        elif choix == "2":
            titre = input("Titre du livre : ")
            quantite = int(input("Quantité : "))
            ajouter_livre(titre, quantite)

        elif choix == "3":
            livres = charger()

            for livre in livres:
                print(livre["titre"], "-", livre["quantite"])

        elif choix == "4":
            print("Au revoir !")
            break

        else:
            print("Choix invalide.")

if __name__ == "__main__":
    menu()