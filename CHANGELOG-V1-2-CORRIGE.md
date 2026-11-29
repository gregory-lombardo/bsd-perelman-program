# CHANGELOG v1.2 CORRIGE - Remplace la version precedente qui disait D=-8 valide (FAUX)
# v1.1 Zenodo (24578630) = corrections + premier test D=-39, valeurs corrigees
# v1.2 = v1.1 inchangee + Kurihara + precisions sur le genre. Ne pas modifier v1.0 ni v1.1.

## CORRECTION IMPORTANTE : D=-8 est EXCLU (pas valide)
# Dans mes messages precedents, j'avais dit : D=-8 valide via factorisation biquadratique
# L(E/K,psi,1) = L(E_{-1},1) * L(E_2,1). C'etait FAUX pour le test Darmon-Rotger.
# Pourquoi : la factorisation L(E,ad0(g),1) = L(E_K,1) * L(E/K, psi/psi^c,1)
# n'est une factorisation en tordues quadratiques QUE si psi/psi^c est un caractere de GENRE (ordre 2).
# Il faut donc D = D1*D2 avec >=2 diviseurs premiers, pour avoir un caractere de genre non trivial.
# - D=-8 (h=1), D=-43 (h=1), D=-83 (h=3) : EXCLUS, pas de caractere de genre.
# - D=-39 = (-3)*13 : UNIQUE candidat, groupe de classes cyclique d'ordre 4, psi d'ordre 4, psi^2 = genre.
# Le fichier Second-Facteur-D8.txt et Test-389a1-P11-G-V1-1.py (avec tirets) sont donc DEPRECIES, ne pas utiliser.
# Le fichier de reference est Test_389a1_P11_G_v1.1.py (avec underscores) et Resultats_L_corriges_v1.1.txt.

## Valeurs corrigees (comptage points exact p<=14000, script verif_389a1_tordues.py)
# Controle : L(E,1) pour 389a1 = 0 a 1e-16. APPROXIMATIONS, pas preuve.
# Anciennes valeurs FAUSSES -> Nouvelles valeurs CORRIGEES :
# D=-8  : 2.79 FAUX -> 2.114 CORRIGE (mais exclu du test genre)
# D=-39 : 1.26 FAUX -> 1.033 CORRIGE
# D=-43 : 10.825 (inchange, mais exclu du test genre)
# D=-83 : 0.869 (inchange, mais exclu du test genre)
# Facteurs pour D=-39 = (-3)*13 :
# D=-3 : L ~ 4.19 (w=+1)
# D=13 : L ~ 5.52 (w=+1)
# Donc L(E,ad0(g),1) = L(E_-39,1) * L(E_-3,1) * L(E_13,1) ~ 1.033 * 4.19 * 5.52 != 0 (numerique)
# C'est le seul candidat valide pour la condition L(E,ad0(g),1) != 0 de Darmon-Rotger.

## Ajouts v1.2 (elements supplementaires par rapport a v1.1 Zenodo)
# 1. Kurihara : n=397*991, a_397=24, a_991=-53, verifies en SageCell par l'auteur (397 24 2 / 991 -53 2)
#    Correction : somme simple sum [a/l] = 0 (relations de Manin), il faut la somme ponderee
#    delta_l = sum i * [a/l] ou a = g^i mod l, g racine primitive.
#    A verifier avec le code corrige (log_table, pas discrete_log).
#    Si delta_397 et delta_991 != 0 mod 11, alors delta_{397*991} != 0 par produit de Kim.
# 2. Clarification genre : D=-8,-43,-83 exclus, seul D=-39 admet un caractere de genre avec 11 decompose.
# 3. Valeurs corrigees ci-dessus, avec controle d'independance en t (1.0 vs 1.25).

## Ce que v1.2 ne prouve pas
# Aucune preuve de BSD. Aucune construction complete d'un systeme d'Euler de rang 2.
# Aucune preuve de finitude de Sha. Resultats numeriques uniquement.
# Calculer kappa_11 elle-meme reste a faire : tres difficile.

## Fichiers v1.2
# - CHANGELOG_v1.2_CORRIGE.md (ce fichier, remplace CHANGELOG_v1.2.md precedent)
# - Kurihara_389a1_p11.py (verification, code SageCell corrige)
# - Resultats_L_corriges_v1.1.txt (deja en v1.1, a garder)
# - Test_389a1_P11_G_v1.1.py (version corrigee avec underscores, reference)
# - verif_389a1_tordues.py (script de calcul exact)

## Ordre
# 1. Verifier delta_l avec code corrige SageCell
# 2. Zenodo : New version -> v1.2, uploader v1.1 + nouveaux fichiers, description ci-dessus
# 3. GitHub : commit v1.2, puis OpenTimestamps sur ZIP v1.2
