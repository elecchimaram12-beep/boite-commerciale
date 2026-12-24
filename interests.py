```python
# Programme de calcul des interets

capital = float(input("Donnez le capital initial : "))
taux = float(input("Donnez le taux annuel en % : "))
duree = float(input("Donnez la duree en annees : "))

# Calcul des interets simples
interets_simples = capital * (taux / 100) * duree
montant_simple = capital + interets_simples

# Calcul des interets composes
montant_compose = capital * (1 + taux / 100) ** duree
interets_compose = montant_compose - capital

# Affichage des resultats
print("\n--- RESULTATS ---")
print("Interets simples :", round(interets_simples, 2), "DT")
print("Montant simple :", round(montant_simple, 2), "DT")

print("Interets composes :", round(interets_compose, 2), "DT")
print("Montant compose :", round(montant_compose, 2), "DT")
```