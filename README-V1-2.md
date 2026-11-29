# BSD Rank 2 - Perelman Program - v1.2 CORRIGEE
Auteur : Gregory Lombardo
Date : 27 novembre 2026
DOI v1.0 : 10.5281/zenodo.24577591
DOI v1.1 : 10.5281/zenodo.24578630
DOI v1.2 : a completer apres depot Zenodo New version

## Ce que contient cette v1.2
- CHANGELOG_v1.2_CORRIGE.md : journal des corrections
- VERIFICATION_KURIHARA_v1.2_CORRIGEE.md : protocole de verification Kurihara corrige
- Kurihara_389a1_p11.py : code / protocole Kurihara pour 389a1, p=11, n=397*991
- Resultats_L_corriges_v1.1.txt : valeurs corrigees (comptage exact p<=14000)
- Test_389a1_P11_G_v1.1.py : test Darmon-Rotger corrige, seul D=-39 valide
- verif_389a1_tordues.py : script de calcul Python pur

## Correction majeure par rapport a la v1.1 PDF
L'ancienne verification v1.1 (PDF) disait : "D=-8 valide, Second_Facteur_D8.txt".
C'etait FAUX. 
- D=-8, D=-43, D=-83 : EXCLUS, pas de caractere de genre.
- Seul D=-39 = (-3)*13 admet un caractere de genre non trivial avec 11 decompose.
- Valeurs corrigees : D=-8 L~2.114 (ancienne 2.79 FAUSSE), D=-39 L~1.033 (ancienne 1.26 FAUSSE)
- L(E,ad0(g),1) = L(E_-39)*L(E_-3)*L(E_13) ~ 1.033*4.19*5.52 != 0 (numerique) pour D=-39 uniquement.

## Fichier DEPRECIE, NON INCLUS dans ce ZIP
- Second-Facteur-D8.txt / Second_Facteur_D8.txt : ancienne factorisation biquadratique avec K(i).
  Elle correspond a un autre psi, pas au psi/psi^c de genre qu'il faut pour g.
  Ne pas utiliser comme resultat valide. Garde comme archive de l'erreur uniquement.

## Kurihara - etat
- Check A VERIFIE en SageCell par l'auteur : 397 24 2 / 991 -53 2
  a_397=24, a_991=-53, les deux premiers de Kolyvagin.
- Check B : det M_loc = 2 dans F11 attendu (litterature Kim, AMRAL), a re-verifier.
- Check C : delta_n != 0 mod 11 en cours. Somme simple = 0 (Manin, normal).
  Il faut la somme ponderee delta_l = sum i * [a/l], a = g^i mod l.
  Code corrige dans VERIFICATION_KURIHARA_v1.2_CORRIGEE.md (log_table, pas discrete_log).

## Ce que v1.2 ne prouve pas
Aucune preuve de BSD. Aucune construction complete d'un systeme d'Euler de rang 2.
Aucune preuve de finitude de Sha. Resultats numeriques uniquement.
Calculer kappa_11 elle-meme reste a faire : tres difficile.

## Ordre de depot
1. Zenodo : New version sur la fiche existante -> v1.2, uploader ce ZIP + fichiers, description ci-dessus
2. GitHub : commit v1.2, puis OpenTimestamps sur ce ZIP
3. Ne pas modifier v1.0 ni v1.1.
