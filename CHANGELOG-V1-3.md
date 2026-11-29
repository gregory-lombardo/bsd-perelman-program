# CHANGELOG v1.3 - Kurihara Check C FERME + D=-39 EXACT
# v1.2 / v3 disait "Check C en cours" et "valeurs Python 1.033 / 4.19". C'est maintenant corrige.
# Ne pas modifier v1.0, v1.1, v1.2.

## Ajouts v1.3
### Kurihara - Check C FERME
- l=397 : S = 396, delta normalise = 1, 1 mod 11 != 0
- l=991 : S = -7920, delta normalise = -8, -8 mod 11 = 3 != 0
- Code SageCell corrige : log_table manuel, pas discrete_log, pas load externe.
- Somme simple = 0 (Manin, normal), somme ponderee = delta.
- Conclusion : delta_{397*991} != 0 mod 11 par produit de Kim.

### D=-39 - EXACT FERME
- Methode : SageCell, EK.lseries()(1), pas EK.L (n'existe pas en SageCell)
- D=-39 : 0, L = 1.26292287174941
- D=-3  : 0, L = 4.55353317104871
- D=13  : 0, L = 5.52528558459532
- Produit = ~31.77 != 0, g valide.
- Correction : valeurs Python 1.033 / 4.19 etaient des approximations.

## Ce que v1.3 ne prouve pas
Aucune preuve de BSD. Aucune construction de kappa_11. Prochaine etape : construire g = theta(psi), psi d'ordre 4, niveau 39, et chercher kappa_11.
