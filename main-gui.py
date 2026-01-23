import requests
import tkinter as tk
from tkinter import ttk, scrolledtext
from datetime import datetime

def charger_pays():
    url = "https://date.nager.at/api/v3/AvailableCountries"
    try:
        reponse = requests.get(url)
        reponse.raise_for_status()
        return reponse.json()
    except Exception as e:
        print(f"Erreur lors du chargement des pays : {e}")
        return []

pays_liste=charger_pays()
dict_pays={p["key"]: p["value"] for p in pays_liste}
codes_pays=list(dict_pays.keys())
    
def charger_jours_feries():
    annee = annee_var.get()
    pays = pays_var.get()
    url = f"https://date.nager.at/api/v3/publicholidays/{annee}/{pays}"
    try:
        reponse = requests.get(url)
        reponse.raise_for_status()
        jours = reponse.json()
        zone_texte.delete(1.0, tk.END)
        for jour in jours:
            zone_texte.insert(tk.END, f"{jour['date']} → {jour['localName']:30} ({jour['name']})\n")
    except Exception as e:
        zone_texte.delete(1.0, tk.END)
        zone_texte.insert(tk.END, f"Erreur : {e}")

fenetre = tk.Tk()
fenetre.title("Jours Fériés - API Explorer")
fenetre.geometry("600x500")

annee_var=tk.StringVar()
pays_var=tk.StringVar()

bouton_charger = tk.Button(fenetre, text="Charger les jours fériés", command=charger_jours_feries)
zone_texte = scrolledtext.ScrolledText(fenetre, wrap=tk.WORD, width=70, height=20)

# Liste des années disponibles
annee_actuelle = datetime.now().year
annees = [str(annee_actuelle + i) for i in range(0, 6)]
annee_var.set(annees[0])


 # Menus déroulants avec ttk.Combobox

combo_pays = ttk.Combobox(fenetre, textvariable=pays_var, values=sorted(codes_pays), state="readonly")


label_annee=tk.Label(fenetre,text="Année :")
label_annee.pack(pady=5)
combo_annee = ttk.Combobox(fenetre, textvariable=annee_var, values=annees, state="readonly")
combo_annee.pack()




fenetre.mainloop()