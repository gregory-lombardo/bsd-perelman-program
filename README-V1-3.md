# BSD Rank 2 - Perelman Program - v1.3 / Zenodo v4 (a venir)
Auteur : Gregory Lombardo
DOI v1.0 : 10.5281/zenodo.24577591
DOI v1.1 : 10.5281/zenodo.24578630
DOI v1.2 / v3 : 10.5281/zenodo.24659309
DOI v1.3 / v4 : a completer apres depot Zenodo New version

## Ce que ferme cette v1.3
1. Kurihara Check C FERME (SageCell auteur, 29 nov 2026)
   - delta_397 normalise = 1, 1 mod 11 != 0
   - delta_991 normalise = -8, -8 mod 11 = 3 != 0
   - Donc delta_{397*991} != 0 mod 11 par produit de Kim.
   - Systeme de Kato non trivial en rang 2.
2. D=-39 confirme en EXACT (SageCell auteur, 29 nov 2026, EK.lseries()(1))
   - D=-39 : rang analytique = 0, L = 1.26292287174941
   - D=-3  : rang analytique = 0, L = 4.55353317104871
   - D=13  : rang analytique = 0, L = 5.52528558459532
   - Produit L(E,ad0(g),1) = 1.2629 * 4.5535 * 5.5252 = ~31.77 != 0
   - g de niveau 39 valide pour Darmon-Rotger.
   - Note : les valeurs Python 1.033 et 4.19 etaient des approximations (troncature).
     Les valeurs Sage ci-dessus sont les references exactes.

## Rappel correction majeure v1.2
- D=-8, D=-43, D=-83 : EXCLUS, pas de caractere de genre.
- Seul D=-39 = (-3)*13 admet un caractere de genre non trivial avec 11 decompose.
- Second_Facteur_D8.txt DEPRECIE, NON INCLUS comme resultat valide.

## Ce que v1.3 ne prouve pas
Aucune preuve de BSD. Aucune construction complete d'un systeme d'Euler de rang 2.
Aucune preuve de finitude de Sha. Resultats numeriques / SageCell uniquement.
Construire g = theta(psi) de niveau 39 et chercher kappa_11 reste a faire.

## Ordre de depot
1. Zenodo : New version -> v1.3 / v4, uploader ce ZIP
2. GitHub : upload via site, sans lignes de commandes
3. OpenTimestamps : glisser ce ZIP sur opentimestamps.org, telecharger .ots, uploader .ots sur GitHub
4. Ne pas modifier v1.0, v1.1, v1.2 / v3.
