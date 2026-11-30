"""E.1 Structure of the atom : contenu rédigé par W4ss Academy pour l'export de l'index (questions_E1.json).

- METHODS : réponse et méthode (en français) des QCM sans figure ; la réponse doit être celle de
  data/paper1a.js (vérifié par import_index.py). Vérifications :
      SPM.1A.HL.TZ0.40  d = k(2e)(79e)/E = 8.99e9 × 158 × 1.6e-19 / 5.5e6 = 4.1e-14 m
      20N.1A.HL.TZ0.38  R = 6 fm ; A = (6 / 1.2)^3 = 125
      SPM.1A.HL.TZ0.38  E0 (1/4 − 1/16) = 3E0/16
- EXTRA_P2 : 23M.2.HL.TZ1.8 (b)(i) et (b)(ii) manquent dans data/paper2.js, mais leur énoncé est complet
  dans l'export ; solution W4ss :
      d = k(2e)(82e)/E = 8.99e9 × 164 × 1.6e-19 / 5.9e6 = 4.0e-14 m
- Les 5 QCM dont le numéro désigne une autre question dans data/paper1a.js sont tronqués dans l'export ou
  ont besoin de leur figure : ils sont écartés.
"""

METHODS = {
    "22N.1A.SL.TZ0.26": ("D", [
        "I : le noyau contient les protons, il est chargé positivement. II : un électron a une masse environ 1/1836 "
        "de celle d'un proton. III : le noyau est 10<sup>5</sup> fois plus petit que l'atome, l'atome est surtout du vide.",
        "Les trois sont vraies → <b>D</b>."]),
    "20N.1A.SL.TZ0.40": ("C", [
        "Dans l'expérience de Geiger-Marsden, la plupart des α traversent la feuille d'or sans être déviés ; "
        "quelques-uns sont déviés de grands angles.",
        "A et D sont faux (la loi de Coulomb explique les déviations ; Bohr vient après), B n'est pas mesuré ici → <b>C</b>."]),
    "SPM.1A.HL.TZ0.40": ("B", [
        "Au plus près, toute l'énergie cinétique est devenue énergie potentielle électrique : "
        "E = k(2e)(79e) / d.",
        "d = 8.99 × 10<sup>9</sup> × 2 × 79 × 1.6 × 10<sup>−19</sup> / (5.5 × 10<sup>6</sup>) "
        "(E en eV, donc on simplifie un e) = 4.1 × 10<sup>−14</sup> m → <b>B</b>."]),
    "20N.1A.HL.TZ0.38": ("C", [
        "Rayon R = 12 / 2 = 6 fm ; R = R<sub>0</sub>A<sup>1/3</sup> avec R<sub>0</sub> = 1.2 fm.",
        "A<sup>1/3</sup> = 6 / 1.2 = 5, donc A = 125 → <b>C</b>."]),
    "21M.1A.HL.TZ2.38": ("B", [
        "R = R<sub>0</sub>A<sup>1/3</sup> : le volume est proportionnel à A, comme la masse.",
        "La densité ne dépend pas de A : ρ<sub>Y</sub> = ρ<sub>X</sub> → <b>B</b>."]),
    "22N.1A.HL.TZ0.39": ("C", [
        "Les transitions atomiques, les γ et les α ont des énergies discrètes (niveaux d'énergie).",
        "En β, l'énergie est partagée avec l'antineutrino : spectre continu → <b>C</b>."]),
    "19M.1A.HL.TZ2.39": ("D", [
        "Modèle de Bohr : l'électron tourne sur une orbite de rayon défini, son moment cinétique est quantifié "
        "(mvr = nh/2π) et son énergie aussi (E = −13.6/n<sup>2</sup> eV).",
        "Les trois → <b>D</b>."]),
    "22N.1A.HL.TZ0.38": ("B", [
        "I (niveaux de l'hydrogène) et III (quantification du moment cinétique) sont du modèle de Bohr.",
        "II est la loi de décroissance radioactive → <b>B</b>."]),
    "23M.1A.HL.TZ1.38": ("B", [
        "mvr = nh/2π, donc v ∝ n / r.",
        "v<sub>2</sub>/v<sub>1</sub> = (2/1) × (1/4) = 1/2 → <b>B</b>."]),
    "SPM.1A.HL.TZ0.38": ("B", [
        "ΔE = E<sub>4</sub> − E<sub>2</sub> = −E<sub>0</sub>/16 + E<sub>0</sub>/4 = 3E<sub>0</sub>/16.",
        "f = ΔE / h = (3/16) × E<sub>0</sub>/h → <b>B</b>."]),
}

EXTRA_QCM = {}
PB = "<sup>207</sup><sub>82</sub>Pb"
# Notation abîmée dans l'export (indices et exposants à plat) : (question, partie) -> [(regex, remplacement)]
FIXES = {
    ("23M.2.HL.TZ1.8", "bi"): [(r"Pb82207", PB), (r"10−14", "10<sup>−14</sup>"),
                               (r"\. Show that", ".</p><p>Show that")],
    ("23M.2.HL.TZ1.8", "bii"): [(r"Pb82207", PB), (r"10−15", "10<sup>−15</sup>")],
}
STEMS = {}
MS_BLOCKS = {}
FULL = ["20N.2.HL.TZ0.10", "19M.2.HL.TZ2.11"]

EXTRA_P2 = {
    ("23M.2.HL.TZ1.8", "bi"): (
        "<p>at closest approach the kinetic energy is all electric potential energy: "
        "E<sub>k</sub> = k(2e)(82e) / d ✓</p>"
        "<p>d = 8.99 × 10<sup>9</sup> × 2 × 82 × (1.6 × 10<sup>−19</sup>)<sup>2</sup> / "
        "(5.9 × 10<sup>6</sup> × 1.6 × 10<sup>−19</sup>) ✓</p>"
        "<p>d = 4.0 × 10<sup>−14</sup> «m» ✓</p>"),
    ("23M.2.HL.TZ1.8", "bii"): (
        "<p>the distance of closest approach «4 × 10<sup>−14</sup> m» is much greater than the radius of the "
        "nucleus «7.1 × 10<sup>−15</sup> m» ✓</p>"
        "<p>so the alpha particles never come within range of the strong nuclear force / only the electrostatic "
        "force acts «so Rutherford scattering applies» ✓</p>"),
}

SUBTOPICS = {"structure": "Structure de l'atome", "diffusion": "Diffusion de Rutherford",
             "rayon": "Rayon et densité du noyau", "spectres": "Spectres atomiques", "bohr": "Modèle de Bohr"}
