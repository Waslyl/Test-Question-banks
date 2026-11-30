"""Sujets HL 2025 (25M TZ1, TZ2, TZ3 ; 25N TZ1, TZ3) : méthodes des QCM et solutions des parties Paper 2.

Les exports « questions_E3_2025.json » et « questions_E1_2025.json » donnent l'énoncé, l'image de l'original
de chaque QCM et la réponse officielle des QCM, mais pas le corrigé des questions Paper 2. Le texte des QCM
vient de la couche texte du PDF (fractions et notations isotopiques à plat) : le QCM est affiché par l'image
de l'original (QCM_IMAGE_ONLY). Les solutions ci-dessous sont rédigées par W4ss Academy.

Vérifications (u = 931.5 MeV c⁻², mₑ = 0.000549 u) :
    25M.2.HL.TZ1.8(d)(i)    4 × 1.007276 + 2 × 0.000549 − 4.001506 = 0.028696 u -> 26.7 MeV
    25M.2.HL.TZ2.7(b)       2 × 1.007276 − 2.013550 − 0.000549 = 0.000453 u -> 0.42 MeV
    25M.2.HL.TZ2.7(c)(iii)  L t / c² = 3.8e26 × 8e9 × 3.16e7 / 9e16 = 1.1e27 kg
                            (même résultat : 4.3e-12 J / (c² × 4 × 1.67e-27 kg) = 0.71 % de 1.5e29 kg)
    25M.2.HL.TZ3.5(a)(ii)   226.02540 − 222.01757 − 4.00260 = 0.00523 u -> 4.87 MeV
    25M.2.HL.TZ3.5(a)(iii)  Eα / E = m_Rn / (m_Rn + mα) = 222 / 226 = 0.982
    25N.2.HL.TZ3.4(b)       203.932254 − 203.928034 − 0.000549 = 0.003671 u -> 3.42 MeV
    25M.2.HL.TZ1.3(b)       λ = ln 2 / (2.69 × 86 400) = 2.98e-6 s⁻¹ ; 5.0 × (1 − 2^(−7/2.69)) = 4.2 mg
    25N.2.HL.TZ1.6(c)       λ = ln 2 / (1.28e9 × 3.16e7) = 1.72e-17 s⁻¹ ; N = 6.0e-4 / 40 × 6.02e23 = 9.0e18
                            A = 155 Bq (158 Bq avec 39.1 g mol⁻¹) ; t = ln(1/0.98) / λ = 1.2e15 s = 3.7e7 ans
    25N.2.HL.TZ3.4(a)       graphe : fond 600 h⁻¹ ; échantillon 2400 h⁻¹ à t = 0, 1200 h⁻¹ (R = 1800) à t = 10 h
    25M.2.HL.TZ3.5(b)       d = 8.99e9 × 158 × 1.6e-19 / 4.8e6 = 4.7e-14 m ; (197 / 27)^(1/3) = 1.94
    25M.2.HL.TZ3.4(c)(iii)  v = c Δλ / λ = 3e8 × 2.9 / 656.1 = 1.3e6 m s⁻¹
    25N.2.HL.TZ3.1(b)       ΔE = 3.40 − 1.51 = 1.89 eV ; λ = hc / ΔE = 658 nm
QCM : 25M.1A.HL.TZ2.36 (0.024/5) / (0.48/235) = 2.35 ; 25M.1A.HL.TZ2.38 N = 4.4/222 × 6.02e23 = 1.19e22,
      λ = 2.5e16 / 1.19e22 = 2.1e-6 s⁻¹ ; 25N.1A.HL.TZ1.37 fond B : 72 − B = 2(40 − B), B = 8 ; 64/8 + 8 = 16.
"""

QCM_IMAGE_ONLY = True

METHODS = {
    # ---------- E.3 ----------
    "25M.1A.HL.TZ1.36": ("A", [
        "Une particule est déviée par un champ électrique et par un champ magnétique si elle est chargée.",
        "α (+2e) et β (±e) sont chargées ; le photon γ ne l'est pas → <b>A</b>."]),
    "25M.1A.HL.TZ1.37": ("A", [
        "Un isotope de X a le même nombre de protons Z.",
        "Une α enlève 2 protons ; deux β<sup>−</sup> en ajoutent 2 (n → p). Bilan : Z inchangé → <b>A</b>."]),
    "25M.1A.HL.TZ2.37": ("A", [
        "I : γ voyage à c, les β (avec une masse) moins vite → vrai. II : γ est plus pénétrant → vrai.",
        "III : γ ionise moins que β → faux → <b>A</b>."]),
    "25M.1A.HL.TZ3.35": ("C", [
        "α : Z = 90 − 2 = 88, A = 232 − 4 = 228. β<sup>−</sup> : Z = 88 + 1 = 89, A ne change pas.",
        "Protons : 89 ; neutrons : 228 − 89 = 139 → <b>C</b>."]),
    "25M.1A.HL.TZ2.36": ("C", [
        "Fusion : 0.024 u libérés pour 2 + 3 = 5 u de combustible ; fission : 0.48 u pour 235 u.",
        "(0.024 / 5) / (0.48 / 235) = 0.0048 / 0.00204 = 2.35 → <b>C</b>."]),
    "25N.1A.HL.TZ3.37": ("C", [
        "Sur le graphe, pour A = 180 : environ 8.0 MeV par nucléon.",
        "Énergie pour séparer tous les nucléons = 180 × 8.0 ≈ 1440 MeV → <b>C</b>."]),
    "25M.1A.HL.TZ2.38": ("C", [
        "N = (4.4 / 222) × 6.02 × 10<sup>23</sup> = 1.19 × 10<sup>22</sup> noyaux.",
        "λ = A / N = 2.5 × 10<sup>16</sup> / 1.19 × 10<sup>22</sup> = 2.1 × 10<sup>−6</sup> s<sup>−1</sup> → <b>C</b>."]),
    "25M.1A.HL.TZ3.36": ("D", [
        "Comptage dû au radon : 420 − 20 = 400 s<sup>−1</sup> ; 8 jours = 2 demi-vies → 400 / 4 = 100.",
        "On rajoute le fond : 100 + 20 = 120 s<sup>−1</sup> → <b>D</b>."]),
    "25N.1A.HL.TZ1.37": ("B", [
        "Fond B : après une demi-vie, la partie due au nucléide est divisée par 2 : 72 − B = 2(40 − B), donc B = 8 s<sup>−1</sup>.",
        "Nucléide : 64 s<sup>−1</sup> au départ ; 150 s = 3 demi-vies → 8 s<sup>−1</sup> ; mesure : 8 + 8 = 16 s<sup>−1</sup> → <b>B</b>."]),
    # ---------- E.1 ----------
    "25M.1A.HL.TZ1.32": ("A", [
        "Z = nombre de protons = 53 ; A = protons + neutrons = 53 + 89 = 142.",
        "Les 54 électrons (ion négatif) ne changent pas la notation du noyau : <sup>142</sup><sub>53</sub>X → <b>A</b>."]),
    "25M.1A.HL.TZ1.33": ("C", [
        "R = R<sub>0</sub>A<sup>1/3</sup> : le volume et la masse sont tous deux proportionnels à A.",
        "La densité nucléaire ne dépend pas de A : droite horizontale → <b>C</b>."]),
    "25M.1A.HL.TZ2.33": ("C", [
        "Énergie cinétique de la α (charge 2e) accélérée sous 7.7 MV : E = 2e × 7.7 × 10<sup>6</sup>.",
        "Au plus près : E = k(2e)(79e) / d, donc d = 158ke<sup>2</sup> / (2e × 7.7 × 10<sup>6</sup>) = 79ke / 7.7 × 10<sup>6</sup> → <b>C</b>."]),
    "25M.1A.HL.TZ3.33": ("D", [
        "R ∝ A<sup>1/3</sup> : 8<sup>1/3</sup> = 2, donc le rayon devient 2R.",
        "La densité nucléaire est la même pour tous les noyaux : ρ → <b>D</b>."]),
    "25N.1A.HL.TZ1.32": ("C", [
        "La plupart des α traversent la feuille et quelques-unes rebondissent : la charge positive est concentrée dans un tout petit noyau.",
        "Cela réfute le modèle où la charge positive remplit tout l'atome (modèle de Thomson) → <b>C</b>."]),
    "25M.1A.HL.TZ2.32": ("D", [
        "La plus grande longueur d'onde correspond au plus petit écart d'énergie (λ = hc / ΔE).",
        "E<sub>4</sub> est la transition n = 3 → n = 2, la plus petite sur le schéma → <b>D</b>."]),
    "25M.1A.HL.TZ3.32": ("C", [
        "Depuis E<sub>4</sub>, l'électron peut redescendre par tous les chemins entre E<sub>4</sub>, E<sub>3</sub>, E<sub>2</sub> et E<sub>1</sub>.",
        "Nombre de transitions différentes entre 4 niveaux : 4 × 3 / 2 = 6 → <b>C</b>."]),
    "25N.1A.HL.TZ1.33": ("A", [
        "E<sub>n</sub> = −13.6 / n<sup>2</sup> eV. X : n = 1 → 3, ΔE = 13.6 × 8/9 ; Y : n = 1 → 2, ΔE = 13.6 × 3/4.",
        "Rapport : (8/9) / (3/4) = 32/27 → <b>A</b>."]),
    "25N.1A.HL.TZ3.33": ("B", [
        "I : chaque élément a son spectre, on identifie la composition → vrai. III : les raies viennent des transitions des électrons → vrai.",
        "II : les spectres ne prouvent pas l'équivalence masse-énergie → faux → <b>B</b>."]),
    "25N.1A.HL.TZ3.34": ("D", [
        "Le modèle de Bohr ne s'applique qu'aux atomes (ou ions) à un seul électron.",
        "L'hélium a 2 électrons : en enlevant un, He<sup>+</sup> n'en a plus qu'un → <b>D</b>."]),
}


def ms(*lines):
    return "".join(f"<p>{x}</p>" for x in lines)


SOLUTIONS = {
    # ---------- E.3 ----------
    "25N.2.HL.TZ1.6(a)(i)": ms("strong nuclear force ✓"),
    "25N.2.HL.TZ1.6(a)(ii)": ms(
        "protons in a nucleus repel each other electrostatically, yet stable nuclei exist ✓",
        "so there must be an attractive force between nucleons, stronger than the electrostatic repulsion at short range ✓",
        "<em>OR</em> deviations from Rutherford scattering when high-energy alpha particles come close to the nucleus"),
    "25M.2.HL.TZ1.3(c)": ms(
        "photon energy E = hf, so each frequency is a fixed, discrete photon energy ✓",
        "1.00 + 1.63 = 2.63 «× 10<sup>20</sup> Hz»: the photon energies match differences between fixed nuclear "
        "energy levels «a one-step transition equals a two-step cascade» ✓"),
    "25M.2.HL.TZ3.5(a)(i)": ms("88 − 2 = 86 ✓"),
    "25N.2.HL.TZ1.6(b)(i)": ms(
        "<sup>40</sup><sub>19</sub>K → <sup>40</sup><sub>20</sub>Ca + <sup>0</sup><sub>−1</sub>e ✓",
        "+ <span style=\"text-decoration:overline\">ν</span><sub>e</sub> «electron antineutrino» ✓"),
    "25N.2.HL.TZ3.4(a)(iv)": ms(
        "alpha particles have a range of only a few cm in air, so they would not reach the detector ✓"),
    "25M.2.HL.TZ1.8(d)(i)": ms(
        "Δm = 4 × 1.007276 + 2 × 0.000549 − 4.001506 = 0.028696 «u» ✓",
        "E = 0.028696 × 931.5 = 26.7 «MeV» ✓",
        "<em>The neutrinos have negligible mass.</em>"),
    "25M.2.HL.TZ2.7(b)": ms(
        "Δm = 2 × 1.007276 − 2.013550 − 0.000549 = 0.000453 «u» ✓",
        "E = 0.000453 × 931.5 ≈ 0.42 «MeV» ✓",
        "<em>The mass of the positron must be included.</em>"),
    "25M.2.HL.TZ2.7(c)(iii)": ms(
        "energy radiated = L t = 3.8 × 10<sup>26</sup> × 8 × 10<sup>9</sup> × 3.16 × 10<sup>7</sup> "
        "= 9.6 × 10<sup>43</sup> «J» ✓",
        "Δm = E / c<sup>2</sup> = 9.6 × 10<sup>43</sup> / (3.0 × 10<sup>8</sup>)<sup>2</sup> ≈ 1.1 × 10<sup>27</sup> «kg» ✓",
        "<em>OR</em> 4.3 × 10<sup>−12</sup> J per 4 protons is 0.71 % of their mass; 0.0071 × 0.10 × 1.5 × 10<sup>30</sup> "
        "≈ 1.1 × 10<sup>27</sup> kg"),
    "25M.2.HL.TZ3.5(a)(ii)": ms(
        "Δm = 226.02540 − 222.01757 − 4.00260 = 0.00523 «u» ✓",
        "E = 0.00523 × 931.5 = 4.87 «MeV» ≈ 5 MeV ✓"),
    "25M.2.HL.TZ3.5(a)(iii)": ms(
        "momentum is conserved and the radium was stationary, so p<sub>α</sub> = p<sub>Rn</sub> and "
        "E<sub>k</sub> = p<sup>2</sup>/2m ✓",
        "E<sub>α</sub> / E<sub>total</sub> = m<sub>Rn</sub> / (m<sub>Rn</sub> + m<sub>α</sub>) = 222 / 226 = 0.98 «98 %» ✓"),
    "25N.2.HL.TZ3.4(a)(iii)": ms(
        "binding energy per nucleon of Bi-204 is smaller than that of Pb-204 ✓",
        "energy is released in the decay, so the product is more tightly bound / more stable ✓"),
    "25N.2.HL.TZ3.4(b)": ms(
        "Δm = 203.932254 − 203.928034 − 0.000549 = 0.003671 «u» ✓",
        "E = 0.003671 × 931.5 = 3.42 «MeV» ✓",
        "<em>Award [1] max if the positron mass is ignored (3.93 MeV).</em>"),
    "25M.2.HL.TZ1.3(b)(i)": ms(
        "λ = ln 2 / (2.69 × 24 × 3600) = 2.98 × 10<sup>−6</sup> «s<sup>−1</sup>» ✓"),
    "25M.2.HL.TZ1.3(b)(ii)": ms(
        "mass of Au remaining = 5.0 × (1/2)<sup>7/2.69</sup> <em>OR</em> 5.0 e<sup>−λt</sup> = 0.82 «mg» ✓",
        "mass of Hg = 5.0 − 0.82 = 4.2 «mg» «same nucleon number, so same mass per nucleus» ✓"),
    "25N.2.HL.TZ1.6(c)(i)": ms(
        "λ = ln 2 / (1.28 × 10<sup>9</sup> × 365 × 24 × 3600) = 1.7 × 10<sup>−17</sup> «s<sup>−1</sup>» ✓"),
    "25N.2.HL.TZ1.6(c)(ii)": ms(
        "mass of K-40 = 5.00 × 0.00012 = 6.0 × 10<sup>−4</sup> «g»; "
        "N = 6.0 × 10<sup>−4</sup> / 40 × 6.02 × 10<sup>23</sup> = 9.0 × 10<sup>18</sup> ✓",
        "A = λN = 1.7 × 10<sup>−17</sup> × 9.0 × 10<sup>18</sup> ≈ 1.5 × 10<sup>2</sup> «Bq» ✓",
        "<em>Accept 150 to 160 Bq (molar mass 40 or 39.1 g mol<sup>−1</sup>).</em>"),
    "25N.2.HL.TZ1.6(c)(iii)": ms(
        "0.98 = e<sup>−λt</sup> so t = ln(1/0.98) / λ ✓",
        "t = 0.0202 / 1.7 × 10<sup>−17</sup> = 1.2 × 10<sup>15</sup> «s» ≈ 3.7 × 10<sup>7</sup> «years» ✓"),
    "25N.2.HL.TZ3.4(a)(i)": ms("600 «hour<sup>−1</sup>» «the count rate the graph levels off to» ✓"),
    "25N.2.HL.TZ3.4(a)(ii)": ms(
        "count rate due to the sample at t = 0: 3000 − 600 = 2400 «hour<sup>−1</sup>» ✓",
        "half of it, 1200, gives a measured count rate of 1200 + 600 = 1800 «hour<sup>−1</sup>» ✓",
        "read from the graph: T<sub>1/2</sub> ≈ 10 «hours» ✓",
        "<em>Award [1] max for 13 hours (background not subtracted).</em>"),
    # ---------- E.1 ----------
    "25M.2.HL.TZ1.3(a)(i)": ms(
        "high-energy alpha particles come close enough to the nucleus to feel the strong nuclear force "
        "«not only the electrostatic force assumed by Rutherford» ✓"),
    "25M.2.HL.TZ1.3(a)(ii)": ms(
        "at E<sub>0</sub>, the distance of closest approach is about equal to the nuclear radius ✓",
        "R ≈ k(2e)(79e) / E<sub>0</sub> ✓"),
    "25M.2.HL.TZ3.5(b)(i)": ms(
        "most alpha particles passed straight through the foil «undeflected» ✓",
        "a few were deflected through large angles / some bounced back ✓"),
    "25M.2.HL.TZ3.5(b)(ii)": ms(
        "most of the atom is empty space ✓",
        "the positive charge and most of the mass are concentrated in a very small nucleus ✓"),
    "25M.2.HL.TZ3.5(b)(iii)": ms(
        "at closest approach E<sub>k</sub> = k(2e)(79e) / d ✓",
        "d = 8.99 × 10<sup>9</sup> × 2 × 79 × (1.6 × 10<sup>−19</sup>)<sup>2</sup> / (4.8 × 10<sup>6</sup> × 1.6 × 10<sup>−19</sup>) ✓",
        "d = 4.7 × 10<sup>−14</sup> «m» ✓"),
    "25M.2.HL.TZ3.5(b)(iv)": ms(
        "R = R<sub>0</sub>A<sup>1/3</sup> so R<sub>Au</sub> / R<sub>Al</sub> = (197 / 27)<sup>1/3</sup> ✓",
        "= 1.9 ✓"),
    "25M.2.HL.TZ1.8(d)(iii)": ms(
        "sunlight is passed through a diffraction grating / spectrometer to give its absorption spectrum ✓",
        "dark lines are found at the wavelengths of the helium spectrum measured in the laboratory ✓"),
    "25M.2.HL.TZ2.7(e)(i)": ms(
        "the observed wavelength is shorter: the light is blueshifted «Doppler effect» ✓",
        "so P is moving towards the Earth because of the rotation of the Sun ✓"),
    "25M.2.HL.TZ3.4(c)(iii)": ms(
        "v = c Δλ / λ = 3.0 × 10<sup>8</sup> × (659.0 − 656.1) / 656.1 ✓",
        "v = 1.3 × 10<sup>6</sup> «m s<sup>−1</sup>» away from the Earth «redshift» ✓"),
    "25N.2.HL.TZ1.7(d)": ms(
        "the light is passed through a diffraction grating / spectrometer to obtain its spectrum ✓",
        "dark absorption lines appear at specific wavelengths «absorbed by the gases of the outer layers» ✓",
        "they are compared with the line spectra of elements measured in the laboratory to identify the elements ✓"),
    "25N.2.HL.TZ3.1(a)": ms("3 ✓"),
    "25N.2.HL.TZ3.1(b)": ms(
        "largest wavelength for the smallest energy difference: −1.51 → −3.40 eV, ΔE = 1.89 eV ✓",
        "ΔE = 1.89 × 1.6 × 10<sup>−19</sup> = 3.0 × 10<sup>−19</sup> «J» ✓",
        "λ = hc / ΔE = 6.63 × 10<sup>−34</sup> × 3.0 × 10<sup>8</sup> / 3.0 × 10<sup>−19</sup> = 6.6 × 10<sup>−7</sup> «m» ✓"),
}

TAGS = {"stabilite": "Isotopes et stabilité", "modes": "Modes de désintégration", "energie": "Énergie de liaison",
        "activite": "Activité et demi-vie", "structure": "Structure de l'atome",
        "rutherford": "Diffusion de Rutherford", "spectres": "Spectres atomiques", "bohr": "Modèle de Bohr"}


# ---------------------------------------------------------------------------------------------------------
# Version mise à jour des exports 2025 : chaque question Paper 2 est donnée en entier (pages originales et
# toutes les sous-parties). Solutions des parties d'un autre chapitre, et consigne de chaque partie.
#
# Vérifications :
#   25N.2.HL.TZ1.6(b)(ii)  λ = h / (mv) = 6.63e-34 / (9.11e-31 × 580) = 1.25e-6 m
#   25M.2.HL.TZ1.8(b)      0.70 × 1360 / 4 = 238 W m⁻² ; εσT⁴ = 0.90 × 5.67e-8 × 288⁴ = 351 W m⁻² ; 351 − 238 = 113
#   25M.2.HL.TZ1.8(c)      1360 × 4π (1.5e11)² = 3.8e26 W
#   25M.2.HL.TZ2.7(c)(i)   1.5e29 kg / (4 × 1.67e-27 kg) × 4.3e-12 J = 9.7e43 J ; / 3.8e26 W = 2.5e17 s = 8.0e9 ans
#   25M.2.HL.TZ2.7(d)      2.9e-3 / 5800 = 5.0e-7 m
#   25M.2.HL.TZ2.7(e)(ii)  Δλ/λ = 0.0044 / 656.2797 = 6.7e-6 ; v = 2.0e3 m s⁻¹ ; T = 2π × 7.0e8 / 2.0e3 = 2.2e6 s = 25 jours
#   25M.2.HL.TZ3.4(b)      graphe 1 : λ = 0.68 m (6 crêtes de 0.2 à 3.6 m) ; graphe 2 : T = 2.0 ms ; v = 340 m s⁻¹
#   25M.2.HL.TZ3.4(c)(ii)  440 (340 + v) = 540 (340 − v) -> v = 34 000 / 980 = 35 m s⁻¹ vers A (440 Hz)
#   25N.2.HL.TZ1.7(b)      d = (1 / 0.74) × 3.086e16 = 4.2e16 m ; L = 0.9² × (5200/5800)⁴ = 0.52 L☉ ;
#                          b / b☉ = 0.52 × (1.5e11 / 4.2e16)² = 6.8e-12
#   25N.2.HL.TZ1.7(c)      λ = 2.9e-3 / 5200 = 5.6e-7 m ; E = hc/λ = 3.6e-19 J (2.2 eV) ; v = c × 7e-5 = 21 km s⁻¹
# ---------------------------------------------------------------------------------------------------------
SOLUTIONS.update({
    "25N.2.HL.TZ1.6(b)(ii)": ms(
        "λ = h / mv = 6.63 × 10<sup>−34</sup> / (9.11 × 10<sup>−31</sup> × 580) = 1.3 × 10<sup>−6</sup> «m» ✓"),
    "25M.2.HL.TZ1.8(a)": ms(
        "the power per unit area of solar radiation arriving at the mean Earth–Sun distance, on a surface perpendicular "
        "to the rays, above the atmosphere «≈ 1.36 kW m<sup>−2</sup>» ✓"),
    "25M.2.HL.TZ1.8(b)(i)": ms(
        "the surface emits infrared radiation whose frequency matches a natural frequency of vibration of the "
        "greenhouse gas molecules, which absorb it «resonance» ✓",
        "the molecules re-emit infrared radiation in all directions, so some of it goes back towards the surface ✓"),
    "25M.2.HL.TZ1.8(b)(ii)": ms(
        "intensity averaged over the whole surface = S / 4 «area 4πR<sup>2</sup>, cross-section πR<sup>2</sup>» ✓",
        "absorbed = (1 − 0.30) × 1360 / 4 = 238 ≈ 240 «W m<sup>−2</sup>» ✓"),
    "25M.2.HL.TZ1.8(b)(iii)": ms(
        "intensity emitted by the surface = εσT<sup>4</sup> = 0.90 × 5.67 × 10<sup>−8</sup> × 288<sup>4</sup> = 351 «W m<sup>−2</sup>» ✓",
        "in equilibrium, emitted = absorbed from the Sun + re-radiated by the atmosphere ✓",
        "re-radiated = 351 − 240 ≈ 110 «W m<sup>−2</sup>» ✓"),
    "25M.2.HL.TZ1.8(c)": ms(
        "the solar constant is the power per unit area at distance d, so P = S × 4πd<sup>2</sup> ✓",
        "P = 1360 × 4π × (1.5 × 10<sup>11</sup>)<sup>2</sup> = 3.8 × 10<sup>26</sup> ≈ 4 × 10<sup>26</sup> «W» ✓"),
    "25M.2.HL.TZ1.8(d)(ii)": ms(
        "fusion releases energy that keeps the core hot, producing an outward radiation / gas pressure ✓",
        "which balances the inward gravitational pull «hydrostatic equilibrium», so the radius stays constant ✓"),
    "25M.2.HL.TZ1.8(e)(i)": ms("red supergiant ✓"),
    "25M.2.HL.TZ1.8(e)(ii)": ms(
        "the Sun fuses hydrogen into helium in its core ✓",
        "Antares has used up the hydrogen in its core; it fuses helium «and heavier elements: carbon, oxygen…» in its core ✓",
        "with hydrogen still fusing in a shell around the core, at much higher temperatures ✓"),
    "25M.2.HL.TZ2.7(a)(i)": ms(
        "the high core temperature «1.5 × 10<sup>7</sup> K» gives the nuclei enough kinetic energy ✓",
        "to overcome the electrostatic repulsion between protons «and come within range of the strong force» ✓",
        "the high core density makes collisions between nuclei frequent enough ✓"),
    "25M.2.HL.TZ2.7(a)(ii)": ms(
        "the outward pressure «radiation and gas» produced by the energy of fusion ✓",
        "balances the inward gravitational force ✓"),
    "25M.2.HL.TZ2.7(c)(i)": ms(
        "mass of hydrogen converted = 0.10 × 1.5 × 10<sup>30</sup> = 1.5 × 10<sup>29</sup> «kg»; number of cycles = "
        "1.5 × 10<sup>29</sup> / (4 × 1.67 × 10<sup>−27</sup>) = 2.2 × 10<sup>55</sup> ✓",
        "energy = 2.2 × 10<sup>55</sup> × 4.3 × 10<sup>−12</sup> = 9.7 × 10<sup>43</sup> «J» ✓",
        "t = 9.7 × 10<sup>43</sup> / 3.8 × 10<sup>26</sup> = 2.5 × 10<sup>17</sup> «s» ≈ 8 × 10<sup>9</sup> years ✓"),
    "25M.2.HL.TZ2.7(c)(ii)": ms(
        "the luminosity stays constant at its current value «OR all the energy comes from these reactions» ✓"),
    "25M.2.HL.TZ2.7(d)": ms(
        "λ<sub>max</sub> = 2.9 × 10<sup>−3</sup> / T ✓",
        "= 2.9 × 10<sup>−3</sup> / 5800 = 5.0 × 10<sup>−7</sup> «m» ✓"),
    "25M.2.HL.TZ2.7(e)(ii)": ms(
        "Δλ / λ = (656.2797 − 656.2753) / 656.2797 = 6.7 × 10<sup>−6</sup> so v = 6.7 × 10<sup>−6</sup> × 3.0 × 10<sup>8</sup> "
        "= 2.0 × 10<sup>3</sup> «m s<sup>−1</sup>» ✓",
        "T = 2πR / v = 2π × 7.0 × 10<sup>8</sup> / 2.0 × 10<sup>3</sup> ✓",
        "T = 2.2 × 10<sup>6</sup> «s» ≈ 25 days ✓"),
    "25M.2.HL.TZ3.4(a)": ms(
        "sound is longitudinal, light is transverse ✓",
        "sound needs a medium, light can travel in a vacuum <em>OR</em> sound is much slower «340 m s<sup>−1</sup> vs "
        "3 × 10<sup>8</sup> m s<sup>−1</sup>» <em>OR</em> sound is mechanical, light is electromagnetic ✓"),
    "25M.2.HL.TZ3.4(b)(i)": ms(
        "wavelength = 0.68 «m» «from graph 1; accept 0.66 to 0.70» ✓",
        "period = 2.0 × 10<sup>−3</sup> «s» «from graph 2» ✓"),
    "25M.2.HL.TZ3.4(b)(ii)": ms("v = λ / T = 0.68 / 2.0 × 10<sup>−3</sup> = 340 «m s<sup>−1</sup>» ✓"),
    "25M.2.HL.TZ3.4(c)(i)": ms(
        "the observed frequency / wavelength differs from the emitted one ✓",
        "when the source and the observer move relative to each other «wavefronts are closer together ahead of a "
        "moving source» ✓"),
    "25M.2.HL.TZ3.4(c)(ii)": ms(
        "moving observer: towards A, f<sub>A</sub>′ = 440 (340 + v)/340; away from B, f<sub>B</sub>′ = 540 (340 − v)/340; "
        "so 440 (340 + v) = 540 (340 − v) ✓",
        "v = 100 × 340 / 980 = 35 «m s<sup>−1</sup>» «towards source A» ✓"),
    "25N.2.HL.TZ1.7(a)(i)": ms(
        "the outward radiation / gas pressure balances the inward gravitational pressure «hydrostatic equilibrium» ✓"),
    "25N.2.HL.TZ1.7(a)(ii)": ms(
        "nuclei must come close enough for the strong force to act despite their electrostatic repulsion, so they need a "
        "very high kinetic energy, i.e. a very high temperature ✓",
        "a high density is needed for collisions to be frequent enough for fusion to be sustained ✓"),
    "25N.2.HL.TZ1.7(a)(iii)": ms(
        "where radiation cannot carry the energy outwards efficiently «large temperature gradient / opaque outer "
        "layers of a cooler star» ✓",
        "hot gas rises and cooler gas sinks, carrying the energy by convection ✓"),
    "25N.2.HL.TZ1.7(b)(i)": ms(
        "d = 1 / 0.74 = 1.35 «pc» = 1.35 × 3.09 × 10<sup>16</sup> = 4.2 × 10<sup>16</sup> «m» ✓"),
    "25N.2.HL.TZ1.7(b)(ii)": ms(
        "L ∝ R<sup>2</sup>T<sup>4</sup>: L<sub>A</sub> / L<sub>☉</sub> = 0.9<sup>2</sup> × (5200/5800)<sup>4</sup> = 0.52 ≈ ½ ✓"),
    "25N.2.HL.TZ1.7(b)(iii)": ms(
        "b = L / 4πd<sup>2</sup> ✓",
        "Earth–Sun distance 1.5 × 10<sup>11</sup> m ✓",
        "b<sub>A</sub> / b<sub>☉</sub> = 0.52 × (1.5 × 10<sup>11</sup> / 4.2 × 10<sup>16</sup>)<sup>2</sup> ≈ 7 × 10<sup>−12</sup> ✓"),
    "25N.2.HL.TZ1.7(c)(i)": ms("λ = 2.9 × 10<sup>−3</sup> / 5200 = 5.6 × 10<sup>−7</sup> «m» ≈ 560 nm ✓"),
    "25N.2.HL.TZ1.7(c)(ii)": ms(
        "E = hc / λ ✓",
        "= 6.63 × 10<sup>−34</sup> × 3.0 × 10<sup>8</sup> / 5.6 × 10<sup>−7</sup> = 3.6 × 10<sup>−19</sup> «J» «2.2 eV» ✓"),
    "25N.2.HL.TZ1.7(c)(iii)": ms(
        "Doppler effect: the wavelength is shorter, a blueshift ✓",
        "so Star A is moving towards the Earth ✓"),
    "25N.2.HL.TZ1.7(c)(iv)": ms(
        "v = c Δλ / λ = 3.0 × 10<sup>5</sup> × 7 × 10<sup>−5</sup> ✓",
        "v = 21 «km s<sup>−1</sup>» ✓"),
})

STATEMENTS = {
    # 25N.2.HL.TZ1.6
    "25N.2.HL.TZ1.6(a)(i)": "State the name of this force.",
    "25N.2.HL.TZ1.6(a)(ii)": "State and explain one piece of evidence that suggests the presence of this force.",
    "25N.2.HL.TZ1.6(b)(i)": "Write down the complete equation for this radioactive decay.",
    "25N.2.HL.TZ1.6(b)(ii)": "In one decay, a negative beta particle is emitted at a speed of 580 m s<sup>−1</sup>. "
                             "Calculate the de Broglie wavelength of the beta particle.",
    "25N.2.HL.TZ1.6(c)(i)": "Show that the decay constant of potassium-40 is about 1.7 × 10<sup>−17</sup> s<sup>−1</sup>.",
    "25N.2.HL.TZ1.6(c)(ii)": "The mass of one mole of potassium is 39.1 g mol<sup>−1</sup>. Determine the initial activity of "
                             "the sample.",
    "25N.2.HL.TZ1.6(c)(iii)": "Estimate the time taken for the potassium-40 to decrease to 98 % of the initial amount.",
    # 25M.2.HL.TZ1.3
    "25M.2.HL.TZ1.3(a)(i)": "Outline why this deviation from the model occurs.",
    "25M.2.HL.TZ1.3(a)(ii)": "Outline how E<sub>0</sub> can be used to estimate the nuclear radius of gold.",
    "25M.2.HL.TZ1.3(b)(i)": "Calculate, in s<sup>−1</sup>, the decay constant of Au-198.",
    "25M.2.HL.TZ1.3(b)(ii)": "A sample contains 5.0 mg of pure Au-198. Determine the mass of Hg-198 present in the sample "
                             "after one week.",
    "25M.2.HL.TZ1.3(c)": "Explain how this observation provides evidence that nuclear energy levels are discrete.",
    # 25M.2.HL.TZ3.5
    "25M.2.HL.TZ3.5(a)(i)": "Identify the proton number of Rn.",
    "25M.2.HL.TZ3.5(a)(ii)": "Show that the energy released in this decay is about 5 MeV.",
    "25M.2.HL.TZ3.5(a)(iii)": "Show that about 98 % of the energy released is carried by the alpha particle.",
    "25M.2.HL.TZ3.5(b)(i)": "Describe two observations of this experiment.",
    "25M.2.HL.TZ3.5(b)(ii)": "Outline how the experiment was interpreted.",
    "25M.2.HL.TZ3.5(b)(iii)": "In this experiment, <sup>197</sup><sub>79</sub>Au (gold) foil was used. Calculate the "
                              "distance of closest approach for alpha particles of 4.8 MeV in head-on scattering.",
    "25M.2.HL.TZ3.5(b)(iv)": "Calculate the ratio of the radius of a <sup>197</sup><sub>79</sub>Au nucleus to the radius of "
                             "a <sup>27</sup><sub>13</sub>Al nucleus.",
    # 25N.2.HL.TZ3.4
    "25N.2.HL.TZ3.4(a)(i)": "State the background count rate.",
    "25N.2.HL.TZ3.4(a)(ii)": "Estimate the half-life of <sup>204</sup><sub>83</sub>Bi.",
    "25N.2.HL.TZ3.4(a)(iii)": "State and explain how the binding energy per nucleon of <sup>204</sup><sub>83</sub>Bi compares "
                              "with that of <sup>204</sup><sub>82</sub>Pb.",
    "25N.2.HL.TZ3.4(a)(iv)": "The distance between the sample and the detector is 20 cm. State why this would be an "
                             "inappropriate distance for a sample that decayed by alpha decay.",
    "25N.2.HL.TZ3.4(b)": "Nuclear masses: bismuth = 203.932254 u, lead = 203.928034 u. Calculate the energy released in "
                         "the decay of one nucleus of bismuth-204.",
    # 25M.2.HL.TZ1.8
    "25M.2.HL.TZ1.8(a)": "State what is meant by the solar constant.",
    "25M.2.HL.TZ1.8(b)(i)": "Outline the physical mechanism by which some of the radiation emitted by the surface is "
                            "absorbed by greenhouse gases in the atmosphere and re-radiated towards the surface.",
    "25M.2.HL.TZ1.8(b)(ii)": "Show that the average global intensity of radiation absorbed by the surface is about "
                             "240 W m<sup>−2</sup>.",
    "25M.2.HL.TZ1.8(b)(iii)": "Determine the average intensity re-radiated by the atmosphere towards the surface. Assume "
                              "that the emissivity of the surface is 0.90.",
    "25M.2.HL.TZ1.8(c)": "Show, with reference to the solar constant, that the total power radiated by the Sun is about "
                         "4 × 10<sup>26</sup> W.",
    "25M.2.HL.TZ1.8(d)(i)": "The mass of the helium nucleus is 4.001506 u. Calculate, in MeV, the energy released in the "
                            "reaction.",
    "25M.2.HL.TZ1.8(d)(ii)": "Outline the role of fusion reactions in maintaining a stable radius of the Sun.",
    "25M.2.HL.TZ1.8(d)(iii)": "Outline how the presence of helium in the Sun can be confirmed empirically.",
    "25M.2.HL.TZ1.8(e)(i)": "State the star type of Antares.",
    "25M.2.HL.TZ1.8(e)(ii)": "Discuss how nuclear fusion processes in Antares are different from those in the Sun.",
    # 25M.2.HL.TZ2.7
    "25M.2.HL.TZ2.7(a)(i)": "State and explain which of the above features make nuclear fusion in the Sun possible.",
    "25M.2.HL.TZ2.7(a)(ii)": "Outline how the Sun maintains its equilibrium state.",
    "25M.2.HL.TZ2.7(b)": "The nuclear mass of <sup>1</sup><sub>1</sub>H is 1.007276 u and that of <sup>2</sup><sub>1</sub>H "
                         "is 2.013550 u. Estimate the energy released in stage 1 of these reactions.",
    "25M.2.HL.TZ2.7(c)(i)": "Show that the Sun will stay on the main sequence for about 8 × 10<sup>9</sup> years.",
    "25M.2.HL.TZ2.7(c)(ii)": "State one assumption that was made in getting the answer to (c)(i).",
    "25M.2.HL.TZ2.7(c)(iii)": "Estimate the total mass lost by the Sun in this time.",
    "25M.2.HL.TZ2.7(d)": "The surface temperature of the Sun is 5800 K. Determine the peak wavelength in the Sun’s spectrum.",
    "25M.2.HL.TZ2.7(e)(i)": "Explain this observation.",
    "25M.2.HL.TZ2.7(e)(ii)": "Calculate the period of revolution of the Sun.",
    # 25M.2.HL.TZ3.4
    "25M.2.HL.TZ3.4(a)": "Identify two differences between sound waves in air and light waves.",
    "25M.2.HL.TZ3.4(b)(i)": "State the wavelength and the period of the sound wave.",
    "25M.2.HL.TZ3.4(b)(ii)": "Calculate the speed of the sound wave.",
    "25M.2.HL.TZ3.4(c)(i)": "Explain the Doppler effect.",
    "25M.2.HL.TZ3.4(c)(ii)": "A car is moving at constant velocity v between two sources of sound. The sources emit sound at "
                             "440 Hz and at 540 Hz. The driver hears both sounds at the same frequency. The speed of sound "
                             "is 340 m s<sup>−1</sup>. Determine v.",
    "25M.2.HL.TZ3.4(c)(iii)": "The spectrum of light received from a galaxy shows a peak at a wavelength of 659.0 nm. The "
                              "peak corresponds to an atomic transition in the hydrogen atom that emits a wavelength of "
                              "656.1 nm when observed in a laboratory on Earth. Calculate the velocity of the galaxy with "
                              "respect to Earth.",
    # 25N.2.HL.TZ1.7
    "25N.2.HL.TZ1.7(a)(i)": "State how physical stability is maintained in main sequence stars.",
    "25N.2.HL.TZ1.7(a)(ii)": "Explain why nuclear fusion in the core of the star occurs when the temperature and density "
                             "exceed threshold values.",
    "25N.2.HL.TZ1.7(a)(iii)": "Outline why regions of convection form in Star A.",
    "25N.2.HL.TZ1.7(b)(i)": "Calculate, in m, the distance to Star A from Earth.",
    "25N.2.HL.TZ1.7(b)(ii)": "Show that the luminosity of Star A is about half that of the Sun.",
    "25N.2.HL.TZ1.7(b)(iii)": "Deduce the apparent brightness of Star A compared to the apparent brightness of the Sun.",
    "25N.2.HL.TZ1.7(c)(i)": "Show that the peak wavelength emitted from Star A is about 560 nm.",
    "25N.2.HL.TZ1.7(c)(ii)": "Calculate the energy of a photon of light emitted at this peak wavelength.",
    "25N.2.HL.TZ1.7(c)(iii)": "The peak wavelength of the radiation from Star A is measured by an observer on Earth. The "
                              "observed wavelength is 0.007 % less than the value in (c)(i). Outline how this difference "
                              "arises.",
    "25N.2.HL.TZ1.7(c)(iv)": "Determine the speed, in km s<sup>−1</sup>, of Star A relative to Earth.",
    "25N.2.HL.TZ1.7(d)": "Describe how the light from stars is studied to determine their composition.",
    # 25N.2.HL.TZ3.1
    "25N.2.HL.TZ3.1(a)": "State the number of transitions between these levels that result in the emission of photons.",
    "25N.2.HL.TZ3.1(b)": "Calculate the largest photon wavelength for these transitions.",
}
