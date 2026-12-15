import os

print("Environnement :", os.environ.get("APP_ENV", "dev"))
nom = input("Quel est ton nom ? ")
rep = input("Quelle commande liste les conteneurs ? ")
print(f"Bravo {nom} !" if "docker ps" in rep else "Raté, c'est docker ps.")
