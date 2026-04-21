"""
Génère un fichier Excel exemple avec de vraies actions BVC.
Exécute : python generer_exemple.py
"""
import pandas as pd

donnees = {
    "Titre":      ["ATW",    "IAM",    "LHM",     "MNG",     "CSR",   "BCP",   "TQM",     "WAA",     "CMA",     "BOA"],
    "Quantité":   [200,      500,      50,        100,       300,     150,     80,        30,        60,        400],
    "Prix Achat": [420.00,   118.00,   1750.00,   1580.00,   270.00,  240.00,  1200.00,   3800.00,   1500.00,   175.00],
}

df = pd.DataFrame(donnees)
df.to_excel("portefeuille_exemple.xlsx", index=False)

print("=" * 50)
print("✅  Fichier créé : portefeuille_exemple.xlsx")
print("=" * 50)
print("\nColonnes du fichier :")
print("  Titre      → Code de l'action BVC (ex: ATW, IAM)")
print("  Quantité   → Nombre d'actions détenues")
print("  Prix Achat → Prix unitaire d'acquisition (MAD)")
print("\nTout le reste est calculé automatiquement :")
print("  Secteur, Prix actuel, ROE, ROA, PER, Dividende")
print("  VaR, Expected Shortfall, Sharpe, Sortino, etc.")
print("\n→ Importez ce fichier dans le tableau de bord !")
