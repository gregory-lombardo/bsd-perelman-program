# Test concret v1.1 (CORRIGE 27 nov 2026) : 389a1, p=11, g CM de poids 1
# Objectif : verifier L(E, ad0(g), 1) != 0 pour un g CM de poids 1.
# Si oui, Darmon-Rotger predit kappa_p != 0 <=> dim Sel = 2 (CONJECTURE).
# CORRECTIONS par rapport a v1.0 et a la 1re v1.1 :
#  - D=-7, -19, -35 : REJETES (w=-1 => L=0 force)
#  - valeurs numeriques corrigees (voir Resultats_L_corriges.txt)
#  - la factorisation en tordues quadratiques n'est valable que pour un
#    caractere de GENRE (voir section 1) : D=-8,-43,-83 ne conviennent pas.

# 0. Donnees verifiees (comptage de points exact)
# E : y^2 + y = x^3 + x^2 - 2x, conducteur 389, rang 2
# a_p = -2,-2,-3,-5,-4,-3,-6,5 pour p = 2,3,5,7,11,13,17,19
# p = 11 : a11 = -4, #E(F11) = 16 -> bon, ordinaire (a11 != 0 mod 11), p > 3.

# 1. Pourquoi g CM simplifie le test (et quand)
# g = theta(psi), psi caractere de Hecke de K = Q(sqrt(D)), psi != psi^c.
# ad0(g) = eps_K  (+)  Ind_K^Q(psi/psi^c)  (dimension 1 + 2)
# donc L(E, ad0(g), s) = L(E_K, s) * L(E/K, psi/psi^c, s).
# Si psi/psi^c est un caractere de GENRE (ordre 2), D = D1*D2 et :
#   L(E, ad0(g), s) = L(E_D, s) * L(E_D1, s) * L(E_D2, s)
# Il faut donc un D avec >= 2 diviseurs premiers (sinon pas de caractere
# de genre non trivial). D=-8 (h=1), D=-43 (h=1), D=-83 (h=3) sont EXCLUS
# par ce critere. Pour eux le second facteur n'est pas une tordue quadratique.

# 2. Conditions sur K
# (D/11) = +1 : 11 se decompose dans K (g ordinaire en 11)
# w(E_D) = +1 pour chaque tordue concernee :
#   w(E_D) = w(E) * chi_D(-N), N=389, w(E)=+1
#   D<0 : w=+1 <=> (D/389) = -1 ;  D>0 : w=+1 <=> (D/389) = +1
#
# Candidat unique : D = -39 = (-3)*13, groupe de classes cyclique d'ordre 4,
# psi d'ordre 4, psi^2 = caractere de genre. Alors
#   L(E,ad0(g),1) = L(E_-39,1) * L(E_-3,1) * L(E_13,1)
# Valeurs numeriques (approximation, a confirmer) :
#   L(E_-39,1) ~ 1.033 ; L(E_-3,1) ~ 4.19 ; L(E_13,1) ~ 5.52 -> tous != 0

# REJETES : D=-7, -19, -35 : (D/389)=+1 => w=-1 => L=0 force.

# 3. Code SageMath a lancer (valeurs exactes)
# E = EllipticCurve('389a1')
# print("a11 =", E.ap(11), "ordinaire ?", E.ap(11) % 11 != 0)
# for D in [-39, -3, 13]:
#     EK = E.quadratic_twist(D)
#     print("D =", D, "conducteur :", EK.conductor(),
#           "rang analytique :", EK.analytic_rank(), "L(EK,1) =", EK.lseries()(1))

# 4. Code PARI/gp alternatif
# E = ellinit([0,1,1,-2,0]);
# foreach([-39,-3,13], D, EK = elltwist(E, D); print("D=", D, " L=", ellL1(EK)));
# (ellL1 peut renvoyer le Ldual si w=-1 ; verifier ellrootno(EK) = +1)

# 5. Interpretation
# - Si les trois valeurs exactes sont != 0 : g valide pour la condition
#   L(E,ad0(g),1) != 0 de Darmon-Rotger (verifier aussi niveau 39, caractere,
#   ordinarite en 11 dans la litterature).
# - Calculer kappa_11 elle-meme reste a faire : tres difficile.
# - Si kappa_p = 0 pour tous les g valides, le programme tel que formule est faux.
# - Ne pas ecraser la v1.0 Zenodo : ces resultats vont en v1.1.
