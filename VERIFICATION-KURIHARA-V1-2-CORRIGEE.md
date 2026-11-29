# VERIFICATION KURIHARA - 389a1, p=11, n=397*991 - v1.2 CORRIGEE
# Remplace la version v1.1 du PDF (qui contenait l'erreur D=-8 valide).
# Ordre : 1) Verifier Kurihara 2) Dater Zenodo v1.2 3) Depot GitHub
# Ne pas modifier v1.0 (24577591) ni v1.1 (24578630).

## 1. Ce qu'on verifie exactement - Kurihara (INCHANGE, toujours valide)

### Check A - Premiers de Kolyvagin - VERIFIE par l'auteur en SageCell
- l=397 : l mod 11 = 1, a_397 = 24, a_397 mod 11 = 2 = (l+1) mod 11 -> OK
  Resultat SageCell : 397 24 2
- l=991 : l mod 11 = 1, a_991 = -53, a_991 mod 11 = 2 = (l+1) mod 11 -> OK
  Resultat SageCell : 991 -53 2

### Check B - Determinant local - A RE-VERIFIER, non prouve ici
- Attendu litterature (Kim, AMRAL) : det M_loc = 2 dans F11, non nul
- Groupe de Selmer de norme coupe par 397 et 991 = 0
- Si det = 0, on s'arrete.

### Check C - Nombre de Kurihara delta_n != 0 mod 11 - VERIFIE premier par premier (SageCell auteur, 29 nov 2026)
- l=397 : S = sum i*[a/397] = 396 = (397-1)*1
  delta_397 normalise = S/(l-1) = 1, 1 mod 11 = 1 != 0 -> OK
- l=991 : S = sum i*[a/991] = -7920 = (991-1)*(-8)
  delta_991 normalise = S/(l-1) = -8, -8 mod 11 = 3 != 0 -> OK
- Conclusion : delta_397 et delta_991 != 0 mod 11, donc par produit de Kim delta_{397*991} != 0 mod 11.
  Systeme de Kato non trivial en rang 2. Check C FERME.
- n = 397*991 = 393427
- CORRECTION IMPORTANTE : somme simple sum [a/l] = 0 pour les deux (relations de Manin).
  C'est normal, pas un echec. Il faut la somme ponderee par la derivee de Kolyvagin :
  delta_l = sum_i i * [a/l] ou a = g^i mod l, g racine primitive.
- Code SageCell corrige (sans load externe, log_table manuel, pas discrete_log) :
  E = EllipticCurve('389a1')
  M = E.modular_symbol(sign=+1)
  for l in [397,991]:
      g = primitive_root(l)
      log_table = {}
      cur = 1
      for i in range(l-1):
          log_table[cur] = i
          cur = (cur*g) % l
      S = sum(log_table[a] * M(a/l) for a in range(1,l) if gcd(a,l)==1)
      print(l, S, S.numerator() % 11)
- Si delta_397 et delta_991 != 0 mod 11, alors delta_{397*991} != 0 par produit de Kim.
- Si delta_n = 0, essayer un autre n avec un 3e premier de Kolyvagin, ne pas forcer.

## 2. CORRECTION : D=-8 est EXCLU - Ne pas utiliser Second_Facteur_D8.txt
# L'ancien PDF v1.1 disait en sections 4-6 : "v1.1 - Kurihara + D=-8 validation", "D=-8 valide".
# C'etait FAUX. Raison :
# L(E,ad0(g),1) = L(E_K,1) * L(E/K, psi/psi^c,1) n'est une factorisation en tordues quadratiques
# QUE si psi/psi^c est un caractere de GENRE (ordre 2). Il faut D = D1*D2 avec >=2 diviseurs premiers.
# - D=-8 (h=1), D=-43 (h=1), D=-83 (h=3) : EXCLUS, pas de caractere de genre.
# - D=-39 = (-3)*13 : UNIQUE candidat, groupe de classes cyclique d'ordre 4, psi d'ordre 4, psi^2 = genre.
# Valeurs corrigees (comptage exact p<=14000, verif_389a1_tordues.py) :
# D=-8 : 2.79 FAUX -> 2.114 CORRIGE (mais exclu)
# D=-39 : 1.26 FAUX -> 1.033 CORRIGE
# D=-3 : 4.19, D=13 : 5.52
# L(E,ad0(g),1) = 1.033 * 4.19 * 5.52 != 0 (numerique) pour D=-39 uniquement.
# Fichiers DEPRECIES : Second-Facteur-D8.txt, Test-389a1-P11-G-V1-1.py (tirets, D=-8 valide).
# Fichiers de reference : Test_389a1_P11_G_v1.1.py (underscores), Resultats_L_corriges_v1.1.txt.

## 3. Apres verification - Datation Zenodo v1.2
# Ne pas modifier v1.0 ni v1.1. Creer New version sur la fiche existante -> v1.2.
# Uploader : fichiers v1.1 inchanges + nouveaux fichiers v1.2 :
# - Kurihara_389a1_p11.py
# - VERIFICATION_KURIHARA_v1.2_CORRIGEE.md (ce fichier)
# - CHANGELOG_v1.2_CORRIGE.md
# - Resultats_L_corriges_v1.1.txt
# - Test_389a1_P11_G_v1.1.py
# - verif_389a1_tordues.py
# NE PAS uploader Second_Facteur_D8.txt comme resultat valide. Le garder seulement comme archive de l'erreur, avec mention DEPRECIE.
# Titre v1.2 : meme titre + "v1.2 - Kurihara + D=-39 genre, D=-8 exclu"
# Description : "v1.2 corrects v1.1: D=-8 excluded, only D=-39 admits genus character, Kurihara verification in progress. Numerical only, no proof of BSD."

## 4. Apres Zenodo v1.2 - Depot GitHub
# Repo : bsd-rank2-perelman-program
# git add VERIFICATION_KURIHARA_v1.2_CORRIGEE.md CHANGELOG_v1.2_CORRIGE.md Kurihara_389a1_p11.py
# git commit -m "v1.2 - Kurihara + D=-39 genre, D=-8 exclu - Zenodo DOI v1.2 ..."
# git push
# Puis OpenTimestamps sur ZIP v1.2 : ots stamp, upgrade, verify, commit le .ots

## 5. Ce que v1.2 ne prouve pas
# Aucune preuve de BSD. Aucune construction complete d'un systeme d'Euler de rang 2.
# Aucune preuve de finitude de Sha. Resultats numeriques uniquement.
# Calculer kappa_11 elle-meme reste a faire : tres difficile.
