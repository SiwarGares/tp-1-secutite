
import os
import time

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

# ==========================================
# 1. GENERATION DES CLES RSA
# ==========================================

print("========== GENERATION DES CLES RSA ==========")

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

print("Cles RSA generees avec succes !")
print("Taille de la cle RSA : 2048 bits")

# Afficher les caracteristiques des cles
public_numbers = public_key.public_numbers()

print("\n--- CLE PUBLIQUE ---")
print("Exponent (e) :", public_numbers.e)
print("Modulus (n) :", hex(public_numbers.n)[:60], "...")

print("\n--- CLE PRIVEE ---")
private_numbers = private_key.private_numbers()
print("Exponent prive (d) :", hex(private_numbers.d)[:60], "...")

# ==========================================
# 2. LECTURE DU FICHIER ORIGINAL
# ==========================================

with open("donnees_sensibles.txt", "rb") as f:
    data = f.read()

print("\n========== DONNEES ORIGINALES ==========")
print("Texte original :")
print(data.decode())
print("Taille originale :", len(data), "octets")

# ==========================================
# 3. CHIFFREMENT RSA
# ==========================================

print("\n========== CHIFFREMENT RSA ==========")

start = time.perf_counter()

ciphertext = public_key.encrypt(
    data,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

end = time.perf_counter()

print("Texte chiffre (hexadecimal) :")
print(ciphertext.hex())

print("\nTaille du texte chiffre :", len(ciphertext), "octets")
print("Temps de chiffrement :", end - start, "secondes")

# Sauvegarder le texte chiffre
os.makedirs("resultats", exist_ok=True)

with open("resultats/texte_chiffre_rsa.bin", "wb") as f:
    f.write(ciphertext)

print("\nFichier chiffre sauvegarde !")

# ==========================================
# 4. DECHIFFREMENT RSA
# ==========================================

print("\n========== DECHIFFREMENT RSA ==========")

decrypted_data = private_key.decrypt(
    ciphertext,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("Texte apres dechiffrement :")
print(decrypted_data.decode())

# ==========================================
# 5. VERIFICATION
# ==========================================

print("\n========== VERIFICATION ==========")

if data == decrypted_data:
    print("SUCCES : le texte dechiffre est identique au texte original !")
else:
    print("ERREUR : les textes sont differents !")

print("\n========== FIN DU PROGRAMME ==========")
