import json

FICHIER = "data.json"

def charger():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def sauvegarder(livres):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(livres, f, ensure_ascii=False, indent=4)

def ajouter_livre(titre, quantite):
    livres = charger()

    livres.append({
        "titre": titre,
        "quantite": quantite
    })

    sauvegarder(livres)
    print("Livre ajouté avec succès !")

def verifier_disponibilite(titre):
    livres = charger()

    for livre in livres:
        if livre["titre"].lower() == titre.lower():
            return livre["quantite"]

    return 0