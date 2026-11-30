"""Sujets HL 2024 (24M TZ1, 24M TZ2, 24N) : méthodes des QCM et solutions des parties Paper 2.

Les exports « questions_E3_2024.json » et « questions_E1_2024.json » donnent l'énoncé complet (figures
comprises) et la réponse officielle des QCM, mais pas le corrigé des questions Paper 2. Les solutions
ci-dessous sont rédigées par W4ss Academy et affichées comme telles (ce n'est pas le markscheme officiel).

Vérifications :
    24M.2.HL.TZ1.6(d)(i)   4 × 7.074 − (2 × 1.112 + 3 × 2.827) = 28.296 − 10.705 = 17.6 MeV
    24M.2.HL.TZ2.6(b)(ii)  224 × 7.679917 + 4 × 7.073915 − 228 × 7.645074 = 5.52 MeV
    24N.2.HL.TZ0.6(a)(ii)  54 × 0.938272 + 77 × 0.939565 − 1.105 = 121.9 GeV c⁻²
    24N.2.HL.TZ0.6(c)      graphe : A0 = 9.0 × 10⁷ Bq, A = 4.5 × 10⁷ Bq vers t = 5.2 jours ;
                           (1/2)^(25/5.2) = 0.036 (0.031 à 0.038 pour T entre 5.0 et 5.3 jours)
    24M.2.HL.TZ1.6(b)      A0/8 : 3 demi-vies en 37.0 ans -> 12.3 ans
"""

METHODS = {
    # ---------- E.3 ----------
    "24M.1.HL.TZ1.19": ("C", [
        "Ordre des forces : interaction forte (la plus intense), puis électromagnétique, puis faible, puis gravitation.",
        "Les trois forces dans l'ordre décroissant : forte, électromagnétique, gravitation → <b>C</b>."]),
    "24M.1.HL.TZ1.21": ("A", [
        "<sup>17</sup><sub>8</sub>O : 8 protons et 17 − 8 = 9 neutrons.",
        "Énergie de liaison = (masse des nucléons séparés − masse du noyau) c<sup>2</sup> = (8m<sub>p</sub> + 9m<sub>n</sub> − m<sub>O</sub>)c<sup>2</sup> → <b>A</b>."]),
    "24M.1.HL.TZ2.20": ("A", [
        "Conservation des nucléons : 1 + 235 = 141 + x + 3, donc x = 92.",
        "Kr-92 est plus près du pic du fer que Ba-141 : son énergie de liaison par nucléon est plus grande, le rapport est supérieur à 1 → <b>A</b>."]),
    "24M.1.HL.TZ1.20": ("D", [
        "β<sup>+</sup> : un proton devient un neutron ; Z diminue de 1, A ne change pas ; un positron e<sup>+</sup> et un neutrino ν<sub>e</sub> sont émis.",
        "A et B augmentent Z (et B a un e<sup>+</sup> avec un antineutrino) ; C émet un antineutrino avec le positron, ce qui ne conserve pas le nombre leptonique → <b>D</b>."]),
    "24M.1.HL.TZ1.40": ("B", [
        "La probabilité de traverser une barrière par effet tunnel dépend de la hauteur et de la largeur de la barrière.",
        "La constante de désintégration est une conséquence de cette probabilité, pas une cause → <b>B</b>."]),
    "24N.1.HL.TZ0.19": ("C", [
        "Trop de protons : le noyau gagne en stabilité en changeant un proton en neutron.",
        "C'est la désintégration β<sup>+</sup> → <b>C</b>."]),
    "24N.1.HL.TZ0.21": ("D", [
        "β<sup>−</sup> : un quark d devient un quark u en émettant un W<sup>−</sup>, qui donne un électron et un antineutrino.",
        "A (W<sup>+</sup>) et C (u → d) sont faux. Un antineutrino sortant se dessine avec une flèche qui remonte le temps : "
        "son trait va vers le haut et sa flèche pointe vers le sommet. C'est le cas en D, alors qu'en B le trait vient d'en bas → <b>D</b>."]),
    "24M.1.HL.TZ2.39": ("B", [
        "De t = 5 h à t = 20 h : 15 h = 3 demi-vies, donc à t = 5 h il y avait 2<sup>3</sup>N = 8N noyaux.",
        "Activité A = λN = 8Nλ → <b>B</b>."]),
    # ---------- E.1 ----------
    "24M.1.HL.TZ1.38": ("B", [
        "Avec des α de grande énergie, la diffusion s'écarte de la loi de Rutherford quand les α s'approchent assez du noyau pour subir l'interaction forte.",
        "La distance où l'écart apparaît donne la taille du noyau → <b>B</b>."]),
    "24M.1.HL.TZ2.40": ("A", [
        "R = R<sub>0</sub>A<sup>1/3</sup> : tous les noyaux ont la même densité.",
        "Premier minimum de diffraction : sin θ<sub>min</sub> ≈ λ / D. Si D double, θ<sub>min</sub> diminue → <b>A</b>."]),
    "24N.1.HL.TZ0.40": ("B", [
        "R = R<sub>0</sub>A<sup>1/3</sup> avec R<sub>0</sub> = 1.20 fm : A<sup>1/3</sup> = 4.8 / 1.2 = 4.",
        "A = 4<sup>3</sup> = 64 → <b>B</b>."]),
    "24N.1.HL.TZ0.20": ("D", [
        "La fréquence absorbée est f = ΔE / h, avec ΔE l'écart entre deux niveaux (ΔE &gt; 0).",
        "Le plus petit écart est entre E<sub>3</sub> et E<sub>4</sub> : f = (E<sub>4</sub> − E<sub>3</sub>)/h → <b>D</b>."]),
    "24N.1.HL.TZ0.30": ("B", [
        "L'étoile s'approche : décalage vers le bleu, la longueur d'onde observée est plus courte (A ou B).",
        "Δλ / λ = v / c = 0.1 : λ ≈ 590 − 59 ≈ 530 nm, ce qui correspond à la position B → <b>B</b>."]),
}

S = "<p>{}</p>"


def ms(*lines):
    return "".join(S.format(x) for x in lines)


SOLUTIONS = {
    # ---------- E.3 ----------
    "24N.2.HL.TZ0.6(a)(i)": ms(
        "the energy required to «completely» separate a nucleus into its individual nucleons ✓",
        "<em>OR</em> the energy released when a nucleus is formed from its separate nucleons"),
    "24N.2.HL.TZ0.6(a)(ii)": ms(
        "mass of nucleons = 54 × 0.938 272 + 77 × 0.939 565 = 123.01 «GeV c<sup>−2</sup>» ✓",
        "mass of nucleus = 123.01 − 1.105 = 121.9 «GeV c<sup>−2</sup>» ✓"),
    "24N.2.HL.TZ0.6(b)(i)": ms(
        "same number of protons / same proton number / same element ✓",
        "different numbers of neutrons / different nucleon numbers ✓"),
    "24N.2.HL.TZ0.6(b)(ii)": ms(
        "<sup>131</sup>Xe is stable and <sup>133</sup>Xe is not, so the binding energy per nucleon of <sup>131</sup>Xe is "
        "greater ✓"),
    "24N.2.HL.TZ0.6(c)(i)": ms(
        "initial activity 9.0 × 10<sup>7</sup> Bq, half of it 4.5 × 10<sup>7</sup> Bq read from the graph ✓",
        "<em>Accept answers between 5.0 and 5.4 days, e.g.</em> T<sub>1/2</sub> ≈ 5.2 days"),
    "24N.2.HL.TZ0.6(c)(ii)": ms(
        "number of half-lives = 25 / 5.2 = 4.8 ✓",
        "A / A<sub>0</sub> = (1/2)<sup>4.8</sup> <em>OR</em> e<sup>−λt</sup> with λ = ln 2 / 5.2 ✓",
        "≈ 0.036 ✓",
        "<em>Allow ECF from (c)(i): 0.031 to 0.038 for a half-life of 5.0 to 5.3 days.</em>"),
    "24M.2.HL.TZ1.6(a)": ms(
        "the time taken for the activity / the number of undecayed nuclei of a sample to halve ✓"),
    "24M.2.HL.TZ1.6(b)": ms(
        "A<sub>0</sub>/8 = (1/2)<sup>3</sup> A<sub>0</sub> so 3 half-lives in 37.0 years ✓",
        "T<sub>1/2</sub> = 37.0 / 3 = 12.3 «years» ✓"),
    "24M.2.HL.TZ1.6(d)(i)": ms(
        "X is helium-4 / <sup>4</sup><sub>2</sub>He, binding energy 4 × 7.074 = 28.30 «MeV» ✓",
        "energy released = 28.30 − (2 × 1.112 + 3 × 2.827) = 28.30 − 10.71 = 17.6 «MeV» ≈ 18 MeV ✓"),
    "24M.2.HL.TZ2.6(b)(i)": ms(
        "energy is released when the nucleons come together to form the nucleus / binding energy is needed to separate them ✓",
        "by E = Δmc<sup>2</sup> this energy corresponds to a mass, so the separate nucleons have more mass than the nucleus "
        "«the difference is the mass defect» ✓"),
    "24M.2.HL.TZ2.6(b)(ii)": ms(
        "binding energy of products = 224 × 7.679917 + 4 × 7.073915 = 1748.597 «MeV» "
        "<em>AND</em> binding energy of Th = 228 × 7.645074 = 1743.077 «MeV» ✓",
        "energy released = 1748.597 − 1743.077 = 5.52 «MeV» ✓"),
    "24M.2.HL.TZ2.6(b)(iii)": ms(
        "the radium nucleus is left in an excited state / higher nuclear energy level ✓",
        "it returns to the ground state / a lower level by emitting a gamma photon «of discrete energy» ✓"),
    # ---------- E.1 ----------
    "24M.2.HL.TZ2.10(a)(i)": ms(
        "the electron can only have certain discrete energies / energy is quantized "
        "«E = −13.6/n<sup>2</sup> eV» ✓"),
    "24M.2.HL.TZ2.10(a)(ii)": ms(
        "mvr = nh/2π so v ∝ n / r ✓",
        "v<sub>2</sub> / v<sub>1</sub> = (2/1) × (1/4) = 0.5 ✓"),
    "24M.2.HL.TZ2.10(b)": ms(
        "<b>Bohr:</b> the electron is a particle in an orbit of definite radius «r ∝ n<sup>2</sup>» ✓",
        "<b>wave function:</b> the electron has no definite position or radius, only a probability of being found at a "
        "given distance «|ψ|<sup>2</sup>» ✓",
        "<em>OR</em> similarity: the most probable distance in the ground state equals the Bohr radius / both models "
        "give discrete energy levels"),
}

TAGS = {"stability": "Isotopes et stabilité", "binding": "Énergie de liaison", "modes": "Modes de désintégration",
        "activity": "Activité et demi-vie", "nucleus": "Taille du noyau", "spectra": "Spectres atomiques",
        "bohr": "Modèle de Bohr"}
