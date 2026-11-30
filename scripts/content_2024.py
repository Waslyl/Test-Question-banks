"""Sujets HL 2024 (24M TZ1, 24M TZ2, 24N) : méthodes des QCM et solutions des parties Paper 2.

Les exports « questions_E3_2024.json » et « questions_E1_2024.json » donnent la réponse officielle des QCM, mais
pas le corrigé des questions Paper 2. Leur version mise à jour donne chaque question Paper 2 en entier (pages
originales et toutes les sous-parties, avec leur chapitre) : toutes les parties sont affichées, y compris celles
d'un autre chapitre ; leur consigne est dans STATEMENTS. Les solutions
ci-dessous sont rédigées par W4ss Academy et affichées comme telles (ce n'est pas le markscheme officiel).

Vérifications :
    24M.2.HL.TZ1.6(d)(i)   4 × 7.074 − (2 × 1.112 + 3 × 2.827) = 28.296 − 10.705 = 17.6 MeV
    24M.2.HL.TZ2.6(b)(ii)  224 × 7.679917 + 4 × 7.073915 − 228 × 7.645074 = 5.52 MeV
    24N.2.HL.TZ0.6(a)(ii)  54 × 0.938272 + 77 × 0.939565 − 1.105 = 121.9 GeV c⁻²
    24N.2.HL.TZ0.6(c)      graphe : A0 = 9.0 × 10⁷ Bq, A = 4.5 × 10⁷ Bq vers t = 5.2 jours ;
                           (1/2)^(25/5.2) = 0.036 (0.031 à 0.038 pour T entre 5.0 et 5.3 jours)
    24M.2.HL.TZ1.6(b)      A0/8 : 3 demi-vies en 37.0 ans -> 12.3 ans
    24M.2.HL.TZ1.6(d)(ii)  17.6 MeV = 2.82e-12 J pour 5 u = 8.3e-27 kg -> 3.4e14 J kg⁻¹
    24N.2.HL.TZ0.6(b)(iii) 54 protons (uud) et 77 neutrons (udd) : 2 × 54 + 77 = 185 quarks u
    24M.2.HL.TZ2.10(c)     Δp = h / (4π Δx) = 6.63e-34 / (4π × 3e-15) = 1.76e-20 ; E = Δp² / 2m = 9.2e-14 J = 0.58 MeV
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
    # ---------- parties d'un autre chapitre (questions données en entier) ----------
    "24N.2.HL.TZ0.6(b)(iii)": ms(
        "<sup>131</sup><sub>54</sub>Xe has 54 protons «uud» and 131 − 54 = 77 neutrons «udd» ✓",
        "number of up quarks = 2 × 54 + 77 = 185 ✓"),
    "24M.2.HL.TZ1.6(c)": ms("X is helium-4 / <sup>4</sup><sub>2</sub>He / an alpha particle ✓"),
    "24M.2.HL.TZ1.6(d)(ii)": ms(
        "mass of fuel per reaction = 5 u = 5 × 1.66 × 10<sup>−27</sup> = 8.3 × 10<sup>−27</sup> «kg» "
        "<em>AND</em> 17.6 MeV = 2.8 × 10<sup>−12</sup> «J» ✓",
        "energy per kg = 2.8 × 10<sup>−12</sup> / 8.3 × 10<sup>−27</sup> ≈ 3.4 × 10<sup>14</sup> «J» ✓"),
    "24M.2.HL.TZ1.6(d)(iii)": ms(
        "fusion releases about 10<sup>7</sup> times more energy per kg, so a much smaller mass of fuel is needed "
        "«for the same energy» ✓"),
    "24M.2.HL.TZ2.6(a)(i)": ms("a particle that has no internal structure / is not made of smaller particles ✓"),
    "24M.2.HL.TZ2.6(a)(ii)": ms("strong, weak, electromagnetic and gravitational ✓"),
    "24M.2.HL.TZ2.6(a)(iii)": ms(
        "weak interaction ✓",
        "a strange quark changes into an up quark / quark flavour «strangeness» is not conserved, which only the weak "
        "interaction allows ✓"),
    "24M.2.HL.TZ2.10(c)": ms(
        "Δx ≈ 3 × 10<sup>−15</sup> m so Δp ≥ h / (4πΔx) = 6.63 × 10<sup>−34</sup> / (4π × 3 × 10<sup>−15</sup>) "
        "= 1.8 × 10<sup>−20</sup> «kg m s<sup>−1</sup>» ✓",
        "E<sub>k</sub> = Δp<sup>2</sup> / 2m = (1.8 × 10<sup>−20</sup>)<sup>2</sup> / (2 × 1.675 × 10<sup>−27</sup>) "
        "≈ 9 × 10<sup>−14</sup> «J» ≈ 0.6 «MeV» ✓",
        "<em>Allow Δx = 6 × 10<sup>−15</sup> m «diameter»: about 0.14 MeV.</em>"),
}

# Consigne de chaque partie des questions données en entier (le contexte et les figures sont sur les pages
# originales, affichées au-dessus des parties)
STATEMENTS = {
    "24N.2.HL.TZ0.6(a)(i)": "Outline what is meant by binding energy.",
    "24N.2.HL.TZ0.6(a)(ii)": "Calculate, in GeV c<sup>−2</sup>, the mass of a nucleus of <sup>131</sup><sub>54</sub>Xe.",
    "24N.2.HL.TZ0.6(b)(i)": "Outline what is meant by isotopes.",
    "24N.2.HL.TZ0.6(b)(ii)": "<sup>133</sup><sub>54</sub>Xe is radioactive. Suggest how the binding energy per nucleon for "
                             "<sup>131</sup><sub>54</sub>Xe compares with that of <sup>133</sup><sub>54</sub>Xe.",
    "24N.2.HL.TZ0.6(b)(iii)": "Determine the number of up quarks (u quarks) in the nucleus of <sup>131</sup><sub>54</sub>Xe.",
    "24N.2.HL.TZ0.6(c)(i)": "Estimate the half-life of <sup>133</sup><sub>54</sub>Xe.",
    "24N.2.HL.TZ0.6(c)(ii)": "Calculate the activity of the sample after 25 days as a fraction of the initial activity.",
    "24M.2.HL.TZ1.6(a)": "State what is meant by the half-life of a radioactive nuclide.",
    "24M.2.HL.TZ1.6(b)": "Calculate the half-life of tritium.",
    "24M.2.HL.TZ1.6(c)": "Identify nuclide X.",
    "24M.2.HL.TZ1.6(d)(i)": "Show that the energy released in this reaction is about 18 MeV.",
    "24M.2.HL.TZ1.6(d)(ii)": "Hence, estimate the energy, in J, released as a result of fusion of 1 kg of nuclear fuel "
                             "according to this reaction.",
    "24M.2.HL.TZ1.6(d)(iii)": "The specific energy of typical fossil fuels is about 10<sup>7</sup> J kg<sup>−1</sup>. "
                              "Outline, with reference to your answer in (d)(ii), the advantage of nuclear fusion over "
                              "fossil fuels as a source of energy.",
    "24M.2.HL.TZ2.6(a)(i)": "State what is meant by an elementary particle.",
    "24M.2.HL.TZ2.6(a)(ii)": "List the fundamental forces that act on quarks.",
    "24M.2.HL.TZ2.6(a)(iii)": "The lambda baryon (Λ<sup>0</sup>) has quark content uds. It decays according to the reaction "
                              "Λ<sup>0</sup> → p + π<sup>−</sup>. The quark content of the pion is ūd. State and explain "
                              "which fundamental interaction is responsible for this decay.",
    "24M.2.HL.TZ2.6(b)(i)": "By reference to the concept of binding energy, explain why the combined mass of the nucleons "
                            "of a nucleus is greater than the mass of the nucleus.",
    "24M.2.HL.TZ2.6(b)(ii)": "Determine the energy released in the decay <sup>228</sup><sub>90</sub>Th → "
                             "<sup>224</sup><sub>88</sub>Ra + <sup>4</sup><sub>2</sub>He.",
    "24M.2.HL.TZ2.6(b)(iii)": "It is observed that, sometimes, the alpha decay of thorium is accompanied by gamma ray "
                              "emission. Suggest an explanation for this observation.",
    "24M.2.HL.TZ2.10(a)(i)": "In the Bohr model for the hydrogen atom orbital angular momentum is quantized "
                             "(mvr = nh/2π). Outline the effect this has on the electron energy.",
    "24M.2.HL.TZ2.10(a)(ii)": "For the hydrogen atom, the orbit radius of the electron in the n = 2 state is four times "
                              "larger than the orbit radius in the n = 1 state. Determine the ratio v<sub>2</sub>/v<sub>1</sub> "
                              "of the electron speed in the n = 2 state to the speed in the n = 1 state.",
    "24M.2.HL.TZ2.10(b)": "Compare and contrast the Bohr prediction for the radius of an electron orbit in hydrogen to "
                          "that of the description of the electron in terms of a wave function.",
    "24M.2.HL.TZ2.10(c)": "Determine, using the uncertainty principle, the minimum kinetic energy of a neutron inside a "
                          "nucleus of radius 3 × 10<sup>−15</sup> m.",
}

TAGS = {"stability": "Isotopes et stabilité", "binding": "Énergie de liaison", "modes": "Modes de désintégration",
        "activity": "Activité et demi-vie", "nucleus": "Taille du noyau", "spectra": "Spectres atomiques",
        "bohr": "Modèle de Bohr"}
