import requests

def chercher_livre(nom):

    url = "https://openlibrary.org/search.json"

    params = {
        "title": nom,
        "limit": 5
    }

    try:
        reponse = requests.get(
            url, params=params, timeout=10
        )

    except requests.exceptions.RequestException:
        print("Erreur de connexion")
        return None

    if reponse.status_code == 200:

        data = reponse.json()

        return data["docs"]

    else:
        print("Erreur serveur")
        return None