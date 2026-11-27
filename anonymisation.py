
import pandas as pd
import os

# 1. Charger le fichier CSV
df = pd.read_csv("clients.csv")

print("=== DONNEES INITIALES ===")
print(df)

# 2. Créer le dossier resultats
os.makedirs("resultats", exist_ok=True)

# 3. Remplacer les noms et prenoms par des identifiants fictifs
df["nom"] = ["Client" + str(i).zfill(3)
             for i in range(1, len(df) + 1)]

df["prenom"] = "Anonyme"

# 4. Masquer les emails
df["email"] = df["email"].apply(
    lambda x: "xxxxx@" + x.split("@")[1]
)

# 5. Tronquer les numeros de telephone
def masquer_telephone(numero):
    numero = str(numero)

    return numero[:2] + "X" * (len(numero) - 4) + numero[-2:]

df["telephone"] = df["telephone"].apply(masquer_telephone)

# 6. Remplacer les villes par une valeur generique
df["ville"] = "Ville_non_precisee"

# 7. Garder uniquement l'annee de naissance
df["date_naissance"] = pd.to_datetime(
    df["date_naissance"]
).dt.year

# 8. Sauvegarder les donnees anonymisees
df.to_csv("resultats/clients_anonymises.csv", index=False)

print("\n=== DONNEES ANONYMISEES ===")
print(df)

print("\nFichier sauvegarde dans resultats/clients_anonymises.csv")
