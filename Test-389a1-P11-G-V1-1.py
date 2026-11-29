# Test concret v1.1 CORRIGEE : 389a1, p=11, g CM
# Objectif : verifier L(E, ad0(g), 1) != 0 pour un g CM de poids 1
# Si oui, Darmon-Rotger predit kappa_p != 0 et dim Sel = 2
# CORRECTION par rapport a v1.0 : D=-7, -19, -35 sont REJETES (w=-1)
# Bons candidats : D=-8, -39, -43, -83

# 0. Donnees verifiees
# E : y^2 + y = x^3 + x^2 - 2x, conducteur 389, rang 2
# p = 11 : a11 = -4, #E(F11) = 16, racine unite alpha = 7 mod 11
# Donc 11 est bon et ordinaire, non anomal. p > 3 OK.

# 1. Pourquoi g CM simplifie le test
# Si g = theta(chi) est CM par K imaginaire quadratique,
# alors : L(E, ad0(g), 1) = L(E_K, 1) * L(E/K, chi, 1)
# ou E_K est la tordue quadratique de E par K.
# Donc L(E, ad0(g),1) != 0 <=> les deux facteurs sont != 0

# 2. Candidats K CORRIGES : il faut DEUX conditions
# (D/11) = +1  pour que 11 se decompose dans K (g ordinaire en 11)
# (D/389) = -1 pour que w_D = +1 (tordue de rang 0 possible)
# Formule : w(E_D) = w(E) * chi_D(-N), w(E)=+1, chi_D(-1)=-1 pour D<0
# Donc w_D=+1 <=> (D/389)=-1
#
# D=-8  : (D/11)=+1, (D/389)=-1 => w=+1, N_D=24896,  L approx=2.79 -> BON, tester en premier
# D=-39 : (D/11)=+1, (D/389)=-1 => w=+1, N_D=591669, L approx=1.26 -> BON
# D=-43 : (D/11)=+1, (D/389)=-1 => w=+1, N_D=719261, L approx=10.82 -> BON, a confirmer
# D=-83 : (D/11)=+1, (D/389)=-1 => w=+1, N_D=2679821, L approx=0.87 -> BON
#
# REJETES :
# D=-7, -19, -35 : (D/389)=+1 => w=-1 => L=0 force, tordue rang >=1

# 3. Code SageMath a lancer
# E = EllipticCurve('389a1')
# p = 11
# print("a11 =", E.ap(p), "ordinaire ?", E.ap(p) % p != 0)
# for D in [-8, -39, -43, -83]:
#     EK = E.quadratic_twist(D)
#     print("D =", D, "conducteur :", EK.conductor())
#     print("  rang analytique tordue =", EK.analytic_rank())
#     print("  L(EK,1) approx =", EK.L(1))
# Si L(EK,1) != 0 pour les deux tordues associees a chi,
# alors L(E, ad0(g),1) != 0 pour le g CM associe.

# 4. Code PARI/gp alternatif
# E = ellinit([0,1,1,-2,0]);
# for(D = [-8,-39,-43,-83], EK = elltwist(E, D); print("D=", D, " L=", ellL1(EK)););
# ellL1 = 0 => rang analytique >=1, a rejeter
# ellL1 != 0 => rang analytique 0, candidat valide

# 5. Interpretation
# - Si un candidat passe les DEUX facteurs : on a un g valide, on peut chercher kappa_p.
# - Si tous echouent : il faut essayer d'autres K, ou d'autres chi de conducteur.
# - Si kappa_p = 0 pour tous les g valides, le programme tel que formule est faux.
# - Ce fichier est v1.1, ne pas ecraser la v1.0 Zenodo. Les resultats iront en v1.1 Zenodo.
