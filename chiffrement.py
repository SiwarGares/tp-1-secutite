
import os
import time

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# 1. Fonction de generation de la cle secrete
def derive_key(password, salt):

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000
    )

    return kdf.derive(password.encode())


# 2. Lire le fichier sensible
with open("donnees_sensibles.txt", "rb") as f:
    data = f.read()

print("Taille du fichier original :", len(data), "octets")


# 3. Definir le mot de passe
password = "MonMotDePasseSecret123!"

# Generer un sel aleatoire
salt = os.urandom(16)

# Generer la cle AES-256
key = derive_key(password, salt)

print("Taille de la cle :", len(key), "octets")


# 4. Initialiser AES-GCM
aesgcm = AESGCM(key)

# Generer un nonce aleatoire de 12 octets
nonce = os.urandom(12)


# 5. Chiffrer les donnees
start = time.perf_counter()

ciphertext = aesgcm.encrypt(nonce, data, None)

end = time.perf_counter()

temps = end - start


# 6. Creer le dossier resultats
os.makedirs("resultats", exist_ok=True)


# 7. Sauvegarder les fichiers
with open("resultats/texte_chiffre.bin", "wb") as f:
    f.write(ciphertext)

with open("resultats/nonce.bin", "wb") as f:
    f.write(nonce)

with open("resultats/salt.bin", "wb") as f:
    f.write(salt)

# Sauvegarde pour les besoins du TP uniquement
with open("resultats/cle_secrete.bin", "wb") as f:
    f.write(key)


# 8. Afficher les resultats
print("\n=== RESULTATS DU CHIFFREMENT ===")

print("Temps de chiffrement :", temps, "secondes")

print("Taille du cryptogramme :",
      len(ciphertext), "octets")


# 9. Dechiffrement avec la bonne cle
decrypted_data = aesgcm.decrypt(nonce, ciphertext, None)

print("\n=== DECHIFFREMENT ===")
print(decrypted_data.decode())


# 10. Tester avec une mauvaise cle
print("\n=== TEST AVEC UNE MAUVAISE CLE ===")

try:
    wrong_key = os.urandom(32)

    wrong_aesgcm = AESGCM(wrong_key)

    wrong_aesgcm.decrypt(nonce, ciphertext, None)

    print("Dechiffrement reussi")

except Exception:
    print("Erreur : impossible de dechiffrer avec cette cle !")


print("\nTous les tests sont termines.")
