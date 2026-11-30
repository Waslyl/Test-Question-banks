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
