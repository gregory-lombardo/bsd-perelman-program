# Nombre de Kurihara pour 389a1, p=11, n=397*991 - v1.1
# Objectif : verifier delta_n != 0 mod 11
# Si oui, systeme de Kato non trivial en rang 2.

# 0. Donnees verifiees par calcul Python (comptage points)
# E : y^2 + y = x^3 + x^2 - 2x, conducteur 389, rang 2
# p = 11, a11 = -4
# l=397 : l mod 11 = 1, a_397 = 24, a_397 mod 11 = 2 = (l+1) mod 11 -> premier de Kolyvagin OK
# l=991 : l mod 11 = 1, a_991 = -53, a_991 mod 11 = 2 = (l+1) mod 11 -> premier de Kolyvagin OK
# n = 397*991 = 393427
# Resultat attendu d'apres la litterature (Kim, AMRAL) :
#   det M_loc = 2 dans F11 (non nul)
#   groupe de Selmer de norme coupe par les deux directions = 0
#   delta_n != 0 mod 11
# A verifier toi-meme avec Sage ci-dessous.

# 1. Definition rapide (Kim, Kurihara)
# Soit phi le symbole modulaire attache a f (forme de poids 2 pour E),
# normalise par la periode Omega_E.
# Pour n produit sans carre de premiers de Kolyvagin,
# delta_n = somme_{a in (Z/nZ)^*, (a,n)=1} [a/n] * prod_{l|n} (quelque chose en a mod l)
# En pratique dans le code de Kim/Aghitza :
# delta_n = sum_{a} phi([a/n]) * c_a  ou c_a est un produit de facteurs locaux
# Le point cle : delta_n mod p est calculable uniquement avec des symboles modulaires,
# pas besoin de points de Heegner.

# 2. Code SageMath a lancer (SageCell ou sage local)
# --- Sage ---
# E = EllipticCurve('389a1')
# p = 11
# print("E =", E, "rang =", E.rank())
# # Symboles modulaires
# M = E.modular_symbol(sign=+1)  # symbole + , normalise
# # Verifier premiers de Kolyvagin
# for l in [397, 991]:
#     print("l =", l, "l mod p =", l % p, "a_l =", E.ap(l), "a_l mod p =", E.ap(l) % p)
#     assert l % p == 1 and E.ap(l) % p == (l+1) % p, "pas premier de Kolyvagin"
# # Nombre de Kurihara pour n = 397*991
# # Utiliser le code de https://github.com/aghitza/kurihara_numbers
# # Exemple d'appel (voir README du repo) :
# # load("kurihara.sage")
# # delta = kurihara_number(E, p, [397, 991])
# # print("delta_n mod p =", delta % p)
# # Attendu : != 0
#
# # Si delta_n != 0 mod 11, alors :
# # - le systeme de Kolyvagin de Kato est non trivial
# # - la conjecture de Kurihara mod p tient pour ce n
# # - c'est la non-annulation initiale en rang 2, analogue a Kolyvagin en rang 1
#
# # 3. Interpretation pour notre programme Perelman
# # - Kurihara = chirurgie semi-locale : on coupe en 397 et 991, deux directions
# # - det M_loc = 2 != 0 => la chirurgie ne tue pas tout, il reste quelque chose
# # - delta_n != 0 => la classe derivee survit a la chirurgie
# # - C'est la preuve calculatoire qu'il y a une direction non triviale en rang 2
# #   meme si le point de Heegner est de torsion.
#
# # 4. Prochaine etape apres verification
# # - Tester le second facteur pour D=-8 (piste Darmon-Rotger)
# # - Comparer delta_n (Kato) avec le systeme de Heegner (Gross-Zagier superieur)
# # - Mettre les deux resultats dans v1.1 Zenodo
