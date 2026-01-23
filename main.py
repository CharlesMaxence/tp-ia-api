import requests
from datetime import datetime

def afficher_jours_feries(annee, pays="FR"):
    #pays=input("Pour quel pays voulez-vous voir les jours feriés")
    url = f"https://date.nager.at/api/v3/publicholidays/{annee}/{pays}"
    try:
        reponse = requests.get(url)
        reponse.raise_for_status()  # Déclenche une erreur si l’API renvoie un code 4xx ou 5xx
        jours = reponse.json()
    except requests.exceptions.HTTPError as errh:
        print(f"Erreur HTTP : {errh}")
    except requests.exceptions.ConnectionError:
        print("Erreur de connexion – vérifiez votre connexion internet")
    except requests.exceptions.Timeout:
        print("La requête a pris trop de temps")
    except Exception as e:
        print(f"Erreur inattendue : {e}")
    for jour in jours:
        date = jour["date"]
        nom = jour["localName"]
        nom_officiel = jour["name"]
        print(f"{date} → {nom:30} ({nom_officiel})")

if __name__ == "__main__":
    input=("Quelle année ?")
    annee_actuelle = 2026
    print("Programme des jours fériés en France (API date.nager.at)\n")
    
    for annee in [annee_actuelle, annee_actuelle + 1]:
        afficher_jours_feries(annee)
    
    