"""E.3 Radioactive decay : contenu rédigé par W4ss Academy (méthodes des QCM, QCM complétés, introductions).

L'export E.3 (questions_E3_1.json) ne donne ni les réponses des QCM, ni les markschemes, ni l'introduction
des questions Paper 2 récentes (données, équations). Ce fichier complète :

- METHODS : réponse et méthode (en français) des QCM sans figure ; la réponse doit être celle de
  data/paper1a.js (vérifié par import_index.py).
- EXTRA_QCM : deux QCM complets de l'export absents de data/paper1a.js (le numéro y désigne une autre
  question) ; réponse calculée par W4ss Academy :
      19N.1A.SL.TZ0.19  X(A, Z) ; route 1 : α -> P(A-4, Z-2), β- -> Q(A-4, Z-1) ;
                        route 2 : β- -> R(A, Z+1), α -> S(A-4, Z-1) ; Q = S ; A(R) = A(X) -> B
      20N.1A.SL.TZ0.24  E = Δm c² = 8e-6 × 9e16 = 7.2e11 J par heure -> 200 MW ; rendement 50 % -> 100 MW (A)
- STEMS : introductions écrites à partir des données du markscheme officiel, pour que la correction reste
  valable :
      22N.2.HL.TZ0.6 / 22N.2.SL.TZ0.6  Po-210 -> Pb-206 + α ; masses des noyaux 209.93676 u, 205.92945 u,
                        4.00151 u (masses atomiques moins 84 et 82 électrons) ; Δm = 0.0058 u -> 5.4 MeV
      EXE.2.SL.TZ0.18   n + U-235 -> Cs-137 + Rb-95 + 4 n (A = 137 et 95 et « four neutrons » du markscheme ;
                        Z : 55 + 37 = 92) ; énergies de liaison par nucléon 7.591, 8.389, 8.460 MeV ;
                        137 × 8.389 + 95 × 8.460 − 235 × 7.591 = 169 MeV
"""

NOTE = "introduction written by W4ss Academy from the markscheme"


def nuc(sym, z, a):
    """Notation isotopique (MathML) : A en haut, Z en bas, à gauche du symbole."""
    return (f'<math><mmultiscripts><mtext>{sym}</mtext><mprescripts></mprescripts><mn>{z}</mn><mn>{a}</mn>'
            '</mmultiscripts></math>')


PO_INTRO = (
    f"<p>Polonium-210 ({nuc('Po', 84, 210)}) decays by alpha emission into lead-206 ({nuc('Pb', 82, 206)}), "
    "which is stable.</p>"
    f"<p class=\"center\">{nuc('Po', 84, 210)} → {nuc('Pb', 82, 206)} + {nuc('α', 2, 4)}</p>"
    "<p>The following data are available.</p>"
    '<table class="data-table"><tr><td>Mass of a polonium-210 nucleus</td><td>209.93676 u</td></tr>'
    "<tr><td>Mass of a lead-206 nucleus</td><td>205.92945 u</td></tr>"
    "<tr><td>Mass of an alpha particle</td><td>4.00151 u</td></tr>"
    "<tr><td>Unified atomic mass unit</td><td>1 u = 931.5 MeV c<sup>−2</sup></td></tr></table>")

STEMS = {
    "22N.2.HL.TZ0.6": dict(note=NOTE, intro=PO_INTRO),
    "22N.2.SL.TZ0.6": dict(note=NOTE, intro=PO_INTRO),
    "EXE.2.SL.TZ0.18": dict(note=NOTE, intro=(
        "<p>In a nuclear power station, uranium-235 undergoes neutron-induced fission. One possible reaction is</p>"
        f"<p class=\"center\">{nuc('n', 0, 1)} + {nuc('U', 92, 235)} → {nuc('Cs', 55, 137)} + {nuc('Rb', 37, 95)}"
        f" + 4 {nuc('n', 0, 1)}</p>"
        "<p>The following data are available.</p>"
        '<table class="data-table"><tr><th>Nuclide</th><th>Binding energy per nucleon / MeV</th></tr>'
        "<tr><td>uranium-235</td><td>7.591</td></tr><tr><td>caesium-137</td><td>8.389</td></tr>"
        "<tr><td>rubidium-95</td><td>8.460</td></tr></table>")),
}

# Corrections de textes abîmés dans data/paper2.js : (question, partie) -> [(regex, remplacement)]
FIXES = {
    ("EXE.2.SL.TZ0.18", "c"): [(r"spent nuclear fuel\s*(<math.*?</math>)\s*are and cerium-144",
                                r"spent nuclear fuel are caesium-137 (\1) and cerium-144")],
}

EXTRA_QCM = {
    "19N.1A.SL.TZ0.19": ("B", (
        "<p>Nuclide X can decay by two routes. In Route 1 alpha (α) decay is followed by beta-minus (β<sup>−</sup>) "
        "decay. In Route 2 β<sup>−</sup> decay is followed by α decay. P and R are the intermediate products and Q "
        "and S are the final products.</p><p>Which statement is correct?</p>"
        "<p>A. Q and S are different isotopes of the same element.</p>"
        "<p>B. The mass numbers of X and R are the same.</p>"
        "<p>C. The atomic numbers of P and R are the same.</p>"
        "<p>D. X and R are different isotopes of the same element.</p>")),
    "20N.1A.SL.TZ0.24": ("A", (
        "<p>The mass of nuclear fuel in a nuclear reactor decreases at the rate of 8 mg every hour. The overall "
        "reaction process has an efficiency of 50 %. What is the maximum power output of the reactor?</p>"
        "<p>A. 100 MW</p><p>B. 200 MW</p><p>C. 100 GW</p><p>D. 200 GW</p>")),
}

METHODS = {
    # ---------- structure du noyau ----------
    "21M.1A.SL.TZ1.25": ("B", [
        "1 u ≈ masse d'un nucléon ≈ 1 g / N<sub>A</sub> (12 g de carbone 12 contiennent N<sub>A</sub> atomes de 12 u).",
        "Donc u (en g) × N<sub>A</sub> (en mol<sup>−1</sup>) = 1 : leur produit vaut 1 → <b>B</b>."]),
    "22N.1A.SL.TZ0.21": ("D", [
        "Par définition, l'unité de masse atomique est 1/12 de la masse d'un atome de carbone 12 → <b>D</b>."]),
    "23M.1A.HL.TZ1.39": ("D", [
        "R = R<sub>0</sub>A<sup>1/3</sup>, donc V ∝ R<sup>3</sup> ∝ A, et la masse ∝ A.",
        "ρ = masse / volume ∝ A / A : la densité est la même pour tous les noyaux → <b>D</b>."]),
    "23M.1A.SL.TZ1.1": ("C", [
        "Atome : environ 10<sup>−10</sup> m ; noyau : environ 10<sup>−15</sup> m.",
        "Rapport : 10<sup>−10</sup> / 10<sup>−15</sup> = 10<sup>5</sup> → <b>C</b>."]),
    # ---------- modes de désintégration ----------
    "19M.1A.HL.TZ2.40": ("B", [
        "Un photon γ est émis quand le noyau passe d'un niveau d'énergie nucléaire à un niveau inférieur.",
        "Énergies discrètes des photons → niveaux d'énergie <i>nucléaires</i> discrets → <b>B</b>."]),
    "19M.1A.SL.TZ1.26": ("A", [
        "β<sup>−</sup> : n → p + e<sup>−</sup> + ν̄ ; β<sup>+</sup> : p → n + e<sup>+</sup> + ν.",
        "Le nombre de neutrons, de protons et la charge du noyau changent ; le nombre de nucléons A reste le même → <b>A</b>."]),
    "19N.1A.SL.TZ0.21": ("B", [
        "γ : photon sans charge, donc pas dévié par un champ électrique ou magnétique (A et D faux).",
        "Il vient du noyau, pas du nuage électronique (C faux). Il impressionne une plaque photographique → <b>B</b>."]),
    "20N.1A.SL.TZ0.28": ("A", [
        "γ voyage à c dans le vide ; les β ont une masse, donc v &lt; c → A vrai.",
        "B faux (les α ionisent plus), C faux (pas toujours ensemble), D faux (charges opposées → déviations opposées) → <b>A</b>."]),
    "21M.1A.HL.TZ1.40": ("D", [
        "En β, l'énergie libérée est fixe, mais l'énergie des électrons émis prend toutes les valeurs (spectre continu).",
        "Une troisième particule doit emporter le reste de l'énergie : le (anti)neutrino → <b>D</b>."]),
    "23M.1A.SL.TZ2.24": ("D", [
        "Particule α = <sup>4</sup><sub>2</sub>He : Z diminue de 2, A diminue de 4.",
        "Os : Z = 78 − 2 = 76 protons ; A = 175 − 4 = 171 ; neutrons = 171 − 76 = 95 → <b>D</b>."]),
    "19N.1A.SL.TZ0.19": ("B", [
        "Route 1 : α donne P (A − 4, Z − 2), puis β<sup>−</sup> donne Q (A − 4, Z − 1).",
        "Route 2 : β<sup>−</sup> donne R (A, Z + 1), puis α donne S (A − 4, Z − 1).",
        "Q et S sont le même nucléide (A faux) ; Z(P) ≠ Z(R) (C faux) ; X et R sont deux éléments différents (D faux).",
        "β<sup>−</sup> ne change pas A : X et R ont le même nombre de masse → <b>B</b>."]),
    # ---------- demi-vie ----------
    "19N.1A.SL.TZ0.26": ("C", [
        "1/16 = (1/2)<sup>4</sup> : 4 demi-vies en 32 s.",
        "T<sub>1/2</sub> = 32 / 4 = 8 s → <b>C</b>."]),
    "21N.1A.SL.TZ0.24": ("C", [
        "Après 2 demi-vies, il reste 1/4 des atomes X ; 3/4 sont devenus Y.",
        "Y / X = (3/4) / (1/4) = 3 → <b>C</b>."]),
    "22M.1A.SL.TZ1.25": ("B", [
        "24 jours = 3 demi-vies : il reste (1/2)<sup>3</sup> = 1/8 de l'iode ; 7/8 sont devenus du xénon.",
        "Iode / xénon = (1/8) / (7/8) = 1/7 → <b>B</b>."]),
    # ---------- activité ----------
    "19M.1A.HL.TZ1.39": ("C", [
        "4.0 s = la moitié d'une demi-vie : A = A<sub>0</sub> × (1/2)<sup>4/8</sup> = 10 000 / √2.",
        "A ≈ 7100 Bq → <b>C</b> (pas 7500 : la décroissance n'est pas linéaire)."]),
    "19N.1A.HL.TZ0.40": ("A", [
        "Le taux de désintégration est A = λN : il est proportionnel au nombre N de noyaux restants → <b>A</b>."]),
    "21M.1A.HL.TZ2.20": ("B", [
        "A = λN : avec 2N<sub>0</sub> noyaux, l'activité initiale vaut 2A<sub>0</sub>.",
        "Après 3 demi-vies : 2A<sub>0</sub> × (1/2)<sup>3</sup> = A<sub>0</sub>/4 → <b>B</b>."]),
    "22M.1A.HL.TZ1.25": ("D", [
        "I : N = N<sub>0</sub>e<sup>−λt</sup>, décroissance exponentielle. II : la désintégration est spontanée, "
        "elle ne dépend ni de la température ni de la pression. III : elle est aléatoire.",
        "Les trois sont vraies → <b>D</b>."]),
    "22M.1A.HL.TZ1.40": ("D", [
        "λ est la probabilité qu'un noyau se désintègre par unité de temps (unité s<sup>−1</sup>) → <b>D</b>.",
        "B décrit l'activité, pas λ."]),
    "22M.1A.HL.TZ2.38": ("A", [
        "A = λN = (ln 2 / T<sub>1/2</sub>) N.",
        "A<sub>X</sub> / A<sub>Y</sub> = (N<sub>X</sub>/N<sub>Y</sub>) × (T<sub>Y</sub>/T<sub>X</sub>) = (1/2) × (1/2) = 1/4 → <b>A</b>."]),
    "22M.1A.SL.TZ1.26": ("C", [
        "Comptage dû à l'azote : 180 − 20 = 160 coups par seconde.",
        "30 min = 3 demi-vies : 160 / 8 = 20 ; on rajoute le fond : 20 + 20 = 40 coups par seconde → <b>C</b>."]),
    "22M.1A.SL.TZ2.27": ("C", [
        "A : (1/2)<sup>7</sup> = 1/128 ≈ 0.8 % &lt; 1 %, vrai. B et D vrais.",
        "C est faux : la décroissance est exponentielle, il n'y a pas de « temps de vie total » → <b>C</b>."]),
    "SPM.1A.SL.TZ0.23": ("D", [
        "Même demi-vie : les deux activités sont divisées par 4 après 2 demi-vies.",
        "Le rapport reste 4 → <b>D</b>."]),
    # ---------- énergie de liaison ----------
    "19M.1A.SL.TZ1.27": ("B", [
        "<sup>3</sup><sub>2</sub>He : 2 protons et 1 neutron ; défaut de masse = 2m<sub>p</sub> + m<sub>n</sub> − m.",
        "Énergie de liaison = défaut de masse × c<sup>2</sup>, à diviser par 3 nucléons → <b>B</b>."]),
    "21N.1A.SL.TZ0.25": ("B", [
        "Fe-56 : 26 protons et 56 − 26 = 30 neutrons.",
        "Défaut de masse = masse des nucléons séparés − masse du noyau = 26m<sub>p</sub> + 30m<sub>n</sub> − M → <b>B</b>."]),
    "23M.1A.SL.TZ2.23": ("D", [
        "I : définition de l'énergie de liaison. II : E = Δm c<sup>2</sup>. III : c'est aussi l'énergie libérée "
        "quand le noyau se forme à partir de ses nucléons.",
        "Les trois sont vraies → <b>D</b>."]),
    # ---------- applications ----------
    "SPM.1A.HL.TZ0.36": ("C", [
        "I est faux : l'échangeur de chaleur transfère l'énergie du fluide caloporteur vers l'eau (vapeur), pas vers le modérateur.",
        "II vrai (les barres de contrôle absorbent les neutrons) ; III vrai (le modérateur ralentit les neutrons) → <b>C</b>."]),
    "20N.1A.SL.TZ0.24": ("A", [
        "Énergie libérée en une heure : E = Δm c<sup>2</sup> = 8 × 10<sup>−6</sup> × (3 × 10<sup>8</sup>)<sup>2</sup> = 7.2 × 10<sup>11</sup> J.",
        "P = 7.2 × 10<sup>11</sup> / 3600 = 2 × 10<sup>8</sup> W = 200 MW ; avec un rendement de 50 % : 100 MW → <b>A</b>."]),
}
METHODS["SPM.1A.SL.TZ0.24"] = METHODS["SPM.1A.HL.TZ0.36"]

# Markscheme d'une partie quand data/paper2.js mélange les corrigés de plusieurs parties dans un même champ :
# (question, partie de l'export) -> (clé de la partie dans data/paper2.js, numéro du bloc « card-body »)
MS_BLOCKS = {
    ("23M.2.HL.TZ1.5", "bi"): ("i", 0), ("23M.2.HL.TZ1.5", "di"): ("i", 2),
    ("23M.2.SL.TZ1.5", "bi"): ("i", 0), ("23M.2.SL.TZ1.5", "di"): ("i", 2),
    ("23M.2.HL.TZ2.9", "bi"): ("i", 0), ("23M.2.HL.TZ2.9", "ci"): ("i", 1),
    ("23M.2.HL.TZ2.9", "bii"): ("ii", 0), ("23M.2.HL.TZ2.9", "cii"): ("ii", 1),
    ("23M.2.HL.TZ2.9", "biii"): ("iii", 0), ("23M.2.HL.TZ2.9", "ciii"): ("iii", 1),
    ("EXE.2.HL.TZ0.1", "bi"): ("i", 1), ("EXE.2.HL.TZ0.1", "bii"): ("ii", 1),
    ("EXE.2.HL.TZ0.1", "biii"): ("iii", 0), ("EXE.2.HL.TZ0.1", "biv"): ("iv", 0),
}

# Questions données en entier (intro de la source, ou de STEMS, ou question sans intro) ; les autres ne
# montrent que leurs parties E.3, avec un avertissement.
FULL = ["19N.2.SL.TZ0.7", "19M.2.HL.TZ2.11", "EXE.2.SL.TZ0.19", "22N.2.HL.TZ0.6", "22N.2.SL.TZ0.6",
        "EXE.2.SL.TZ0.18"]

SUBTOPICS = {"structure": "Noyau et isotopes", "modes": "Modes de désintégration", "demi_vie": "Demi-vie",
             "activite": "Activité", "energie": "Énergie de liaison", "applications": "Fission et réacteurs"}

# Parties absentes des données mais complètes dans l'export : solution rédigée par W4ss Academy
EXTRA_P2 = {}
