"""Sujets HL de mai 2026 (26M TZ1, TZ2, TZ3) : méthodes des QCM et solutions des parties Paper 2.

Même format que 2025 (content_2025.py) : réponse officielle des QCM et image de l'original, pas de corrigé
pour le Paper 2. Les QCM sont affichés par l'image de l'original (QCM_IMAGE_ONLY), et les solutions
ci-dessous sont rédigées par W4ss Academy.

Vérifications (u = 931.5 MeV c⁻², mₚ = 1.007276 u, mₙ = 1.008665 u, k = 8.99e9, e = 1.6e-19 C) :
    26M.2.HL.TZ1.9(b)(i)    12 × 7.680 − (8 × 7.062 + 4 × 7.074) = 92.16 − 84.79 = 7.37 MeV
    26M.2.HL.TZ2.7(d)(ii)   37 mₚ + 50 mₙ = 87.7025 u ; Δm = 0.8125 u -> 756.8 MeV ; / 87 = 8.70 MeV
    26M.2.HL.TZ3.9(d)(i)    2 × 15.9949 − 27.9769 − 4.0026 = 0.0103 u -> 9.59 MeV (électrons équilibrés)
    26M.2.HL.TZ2.7(c)       Sr / Rb = 0.028 / 2.232 = 0.01254 (même A) ; t = ln(1.01254) / 4.50e-19
                            = 2.77e16 s = 8.8e8 ans
    26M.2.HL.TZ1.9(c)(ii)   T½ = ln 2 / 8e15 = 8.7e-17 s
    26M.2.HL.TZ1.9(b)(iv)   E = k (4e)(2e) / 4.5e-15 = 4.09e-13 J = 2.6 MeV
    26M.2.HL.TZ3.7(a)       Z = Eₖ d / (2 k e²) = 8.0e-13 × 1.61e-14 / (2 × 8.99e9 × 2.56e-38) = 28.0
    26M.2.HL.TZ3.7(b)(i)    R = 1.2e-15 × 58^(1/3) = 4.65e-15 m ; d / R = 3.47
    26M.2.HL.TZ3.7(c)(ii)   d ∝ 1/Eₖ : 5.0 × 3.5 ≈ 17.5 MeV
    26M.2.HL.TZ1.3(b)       hc (1/309 − 1/514) nm⁻¹ = 1240 × (1/309 − 1/514) = 1.60 eV
QCM : 26M.1A.HL.TZ1.37 64 = S + B, 34 = S/4 + B -> S = 40, B = 24 ; 26M.1A.HL.TZ1.33 3k/4 = 54 eV -> k = 72 eV,
      72 (1/4 − 1/9) = 10 eV ; 26M.1A.HL.TZ2.36 N passe de 1000 à 500 vers t = 1200 s = 20 min ;
      26M.1A.HL.TZ3.33 transition 3 : 2.16 eV (574 nm, visible) ; transition 4 : 4.04 eV (307 nm, UV).
"""

QCM_IMAGE_ONLY = True

METHODS = {
    # ---------- E.3 ----------
    "26M.1A.HL.TZ2.35": ("B", [
        "γ n'a pas de charge : pas dévié par un champ électrique (A faux), et il ionise moins que α et β (D faux).",
        "La particule α a une charge +2e (C faux) ; la particule β a une charge ±e → <b>B</b>."]),
    "26M.1A.HL.TZ3.36": ("D", [
        "α = <sup>4</sup><sub>2</sub>He : Z = 89 − 2 = 87 ; A = 225 − 4 = 221.",
        "Neutrons : 221 − 87 = 134 → <b>D</b>."]),
    "26M.1A.HL.TZ3.37": ("B", [
        "β<sup>+</sup> : un proton devient un neutron, avec un positron e<sup>+</sup>.",
        "Le nombre leptonique est conservé : avec un e<sup>+</sup> (antilepton), c'est un neutrino ν qui est émis → <b>B</b>."]),
    "26M.1A.HL.TZ1.36": ("D", [
        "La fusion libère de l'énergie : le noyau Z est plus lié que X et Y séparés.",
        "Son énergie de liaison, donc son défaut de masse, est plus grand : δ<sub>Z</sub> &gt; δ<sub>X</sub> + δ<sub>Y</sub> → <b>D</b>."]),
    "26M.1A.HL.TZ1.37": ("B", [
        "Mesure = échantillon S + fond B : 64 = S + B et, après 2 demi-vies, 34 = S/4 + B.",
        "En soustrayant : 30 = 3S/4, donc S = 40 et B = 64 − 40 = 24 Bq → <b>B</b>."]),
    "26M.1A.HL.TZ1.38": ("A", [
        "A = λN avec λ = ln 2 / T.",
        "A = N ln 2 / T → <b>A</b>."]),
    "26M.1A.HL.TZ2.36": ("A", [
        "Sur le graphe, N = 1000 à t = 0 ; N = 500 vers t = 1200 s.",
        "T<sub>1/2</sub> = 1200 s = 20 minutes → <b>A</b>."]),
    "26M.1A.HL.TZ3.38": ("C", [
        "La probabilité de désintégration par unité de temps est la constante λ = ln 2 / T<sub>1/2</sub>.",
        "Avec T<sub>1/2</sub> en secondes (28 × 3600 s), la probabilité pendant 1 s est ln 2 / (28 × 3600) → <b>C</b>."]),
    # ---------- E.1 ----------
    "26M.1A.HL.TZ2.33": ("C", [
        "R = R<sub>0</sub>A<sup>1/3</sup>, avec A le nombre de nucléons.",
        "Pour <sup>197</sup><sub>79</sub>Au : A = 197, donc R = R<sub>0</sub> ∛197 → <b>C</b>."]),
    "26M.1A.HL.TZ3.32": ("D", [
        "La plupart des α traversent la feuille d'or sans être déviées : l'atome est surtout du vide.",
        "A et B étaient déjà connus ; le noyau n'est pas vide (C) → <b>D</b>."]),
    "26M.1A.HL.TZ1.32": ("A", [
        "Sur le schéma, E<sub>1</sub> est proche de E<sub>2</sub> : E<sub>2</sub> − E<sub>1</sub> = e<sub>1</sub> (le plus petit), "
        "E<sub>1</sub> − E<sub>0</sub> = e<sub>2</sub> et E<sub>2</sub> − E<sub>0</sub> = e<sub>3</sub> (le plus grand).",
        "E<sub>1</sub> = E<sub>0</sub> + e<sub>2</sub> et E<sub>2</sub> = E<sub>0</sub> + e<sub>3</sub> → <b>A</b>."]),
    "26M.1A.HL.TZ2.32": ("C", [
        "ΔE = E<sub>4</sub> − E<sub>2</sub> = (−3.9 + 8.7) eV = (−3.9 + 8.7)e en joules.",
        "λ = hc / ΔE = c × h / ((−3.9 + 8.7)e) → <b>C</b>."]),
    "26M.1A.HL.TZ3.22": ("B", [
        "Une galaxie qui s'éloigne : longueurs d'onde observées plus grandes, fréquences plus petites.",
        "C'est le décalage vers le rouge → <b>B</b>."]),
    "26M.1A.HL.TZ3.33": ("C", [
        "Les transitions 1 et 2 montent : ce sont des absorptions. Les émissions sont 3 et 4.",
        "3 : 4.06 − 1.90 = 2.16 eV, λ ≈ 575 nm (visible) ; 4 : 4.06 − 0.016 = 4.04 eV, λ ≈ 307 nm (UV) → <b>C</b>."]),
    "26M.1A.HL.TZ1.33": ("D", [
        "E<sub>n</sub> = −k/n<sup>2</sup> : n = 1 → 2 demande k(1 − 1/4) = 3k/4 = 54 eV, donc k = 72 eV.",
        "n = 2 → 3 : 72 × (1/4 − 1/9) = 72 × 5/36 = 10 eV → <b>D</b>."]),
}


def ms(*lines):
    return "".join(f"<p>{x}</p>" for x in lines)


SOLUTIONS = {
    # ---------- E.3 ----------
    "26M.2.HL.TZ2.6(d)": ms(
        "ions with the same charge and the same accelerating p.d. but different masses follow different radii "
        "«r = √(2mV/q) / B», so the hydrogen nuclei have the same charge but different masses: isotopes ✓"),
    "26M.2.HL.TZ2.7(d)(i)": ms(
        "beyond A ≈ 20, the binding energy per nucleon is roughly constant «≈ 8 MeV», so each nucleon is bound only "
        "to its nearest neighbours ✓"),
    "26M.2.HL.TZ2.7(a)": ms("beta-minus / β<sup>−</sup> decay «Z increases by 1, A unchanged» ✓"),
    "26M.2.HL.TZ2.7(b)": ms(
        "the energy released in each decay is fixed, but the beta particles have a continuous range of energies ✓",
        "so another «undetected, neutral» particle must carry away the missing energy: the «anti»neutrino ✓"),
    "26M.2.HL.TZ1.9(b)(i)": ms(
        "binding energy of C-12 = 12 × 7.680 = 92.16 «MeV»; of Be-8 + α = 8 × 7.062 + 4 × 7.074 = 84.79 «MeV» ✓",
        "energy released = 92.16 − 84.79 = 7.37 «MeV» ✓"),
    "26M.2.HL.TZ2.7(d)(ii)": ms(
        "Δm = 37 × 1.007276 + 50 × 1.008665 − 86.89 = 0.812 «u» ✓",
        "binding energy = 0.812 × 931.5 = 757 «MeV», per nucleon 757 / 87 = 8.7 «MeV» ✓"),
    "26M.2.HL.TZ3.9(d)(i)": ms(
        "Δm = 2 × 15.9949 − 27.9769 − 4.0026 = 0.0103 «u» «electron masses cancel» ✓",
        "E = 0.0103 × 931.5 = 9.6 «MeV» ✓"),
    "26M.2.HL.TZ3.9(d)(iii)": ms(
        "iron has the highest binding energy per nucleon: fusing heavier nuclei would require energy instead of "
        "releasing it ✓"),
    "26M.2.HL.TZ1.9(c)(ii)": ms(
        "half-life = ln 2 / 8 × 10<sup>15</sup> ≈ 9 × 10<sup>−17</sup> «s»: Be-8 decays almost immediately ✓",
        "so the density of alpha particles «and the temperature» must be very high for a Be-8 nucleus to fuse with an "
        "alpha particle before it decays ✓"),
    "26M.2.HL.TZ2.7(c)": ms(
        "same nucleon number, so N<sub>Sr</sub> / N<sub>Rb</sub> = 0.028 / 2.232 = 0.0125 and "
        "N<sub>0</sub> = N<sub>Rb</sub> + N<sub>Sr</sub> ✓",
        "N<sub>Rb</sub> = N<sub>0</sub> e<sup>−λt</sup> so t = ln(2.260 / 2.232) / 4.50 × 10<sup>−19</sup> "
        "= 2.8 × 10<sup>16</sup> «s» ✓",
        "t = 8.8 × 10<sup>8</sup> «years» ✓"),
    # ---------- E.1 ----------
    "26M.2.HL.TZ1.9(b)(iv)": ms(
        "all the kinetic energy becomes electric potential energy: E = k(4e)(2e) / r ✓",
        "E = 8.99 × 10<sup>9</sup> × 8 × (1.6 × 10<sup>−19</sup>)<sup>2</sup> / 4.5 × 10<sup>−15</sup> = 4.1 × 10<sup>−13</sup> «J» "
        "≈ 2.6 «MeV» ✓"),
    "26M.2.HL.TZ3.7(a)": ms(
        "E<sub>k</sub> = k(2e)(Ze) / d so Z = E<sub>k</sub>d / (2ke<sup>2</sup>) ✓",
        "Z = 5.0 × 10<sup>6</sup> × 1.6 × 10<sup>−19</sup> × 1.61 × 10<sup>−14</sup> / (2 × 8.99 × 10<sup>9</sup> × "
        "(1.6 × 10<sup>−19</sup>)<sup>2</sup>) = 28 ✓"),
    "26M.2.HL.TZ3.7(b)(i)": ms(
        "R = 1.2 × 10<sup>−15</sup> × 58<sup>1/3</sup> = 4.6 × 10<sup>−15</sup> «m» ✓",
        "d / R = 1.61 × 10<sup>−14</sup> / 4.6 × 10<sup>−15</sup> = 3.5 ✓"),
    "26M.2.HL.TZ3.7(b)(ii)": ms(
        "d does not change ✓",
        "d depends only on the charge of the nucleus «and E<sub>k</sub>»; an isotope has the same proton number «only the "
        "number of neutrons changes» ✓"),
    "26M.2.HL.TZ3.7(c)(i)": ms(
        "at higher kinetic energy the alpha particle comes closer to the nucleus ✓",
        "within the range of the strong nuclear force, which Rutherford's «electrostatic only» model does not include ✓"),
    "26M.2.HL.TZ3.7(c)(ii)": ms(
        "d ∝ 1 / E<sub>k</sub>, so d must decrease by a factor 3.5 ✓",
        "E<sub>k</sub> ≈ 3.5 × 5.0 ≈ 18 «MeV» ✓"),
    "26M.2.HL.TZ1.3(a)": ms(
        "white light «continuous spectrum» passes through the cool gas ✓",
        "electrons absorb only photons whose energy equals the difference between two energy levels, and move to a "
        "higher level ✓",
        "the photons re-emitted go in all directions, so dark lines appear at those wavelengths ✓"),
    "26M.2.HL.TZ1.3(b)": ms(
        "E = hc / λ: E<sub>2</sub> − E<sub>0</sub> = 4.02 «eV» and E<sub>1</sub> − E<sub>0</sub> = 2.41 «eV» ✓",
        "E<sub>2</sub> − E<sub>1</sub> = 1.6 «eV» ✓"),
}

TAGS = {"stabilite": "Isotopes et stabilité", "modes": "Modes de désintégration", "energie": "Énergie de liaison",
        "activite": "Activité et demi-vie", "structure": "Structure de l'atome",
        "rutherford": "Diffusion de Rutherford", "spectres": "Spectres atomiques", "bohr": "Modèle de Bohr"}


# ---------------------------------------------------------------------------------------------------------
# Version mise à jour des exports 2026 : chaque question Paper 2 est donnée en entier (pages originales et
# toutes les sous-parties). Solutions des parties d'un autre chapitre, et consigne de chaque partie.
#
# Vérifications :
#   26M.2.HL.TZ2.6         v = √(2 × 1.6e-19 × 1200 / 1.67e-27) = 4.8e5 m s⁻¹ (0.16 % de c) ;
#                          R = mv / qB = 1.67e-27 × 4.8e5 / (1.6e-19 × 0.14) = 3.6e-2 m ;
#                          d = 1 / 520 000 m = 1.92e-6 m ; sin θ₁ = 2 × 656.478e-9 / 1.92e-6 = 0.683 -> θ₁ = 43.1°
#   26M.2.HL.TZ1.9(d)      I ∝ R² : I divisé par 25² = 625, ω multiplié par 625 : 625 / 5.0 s = 125 tours par seconde ;
#                          E = L² / 2I -> E = 625 E₀
#   26M.2.HL.TZ3.9(a)      v∞ = √(1400² − 1200²) = 721 m s⁻¹ ; g = (1100² − 1050²) / (2 × 2.15e4) = 2.5 N kg⁻¹
#   26M.2.HL.TZ3.9(b)(i)   √(2 × 6.67e-11 × 8.0e31 / 1.15e5) = 3.05e8 m s⁻¹
# ---------------------------------------------------------------------------------------------------------
SOLUTIONS.update({
    "26M.2.HL.TZ2.6(a)": ms(
        "qV = ½mv<sup>2</sup> ✓",
        "v = √(2 × 1.6 × 10<sup>−19</sup> × 1200 / 1.67 × 10<sup>−27</sup>) = 4.8 × 10<sup>5</sup> «m s<sup>−1</sup>» ✓"),
    "26M.2.HL.TZ2.6(b)": ms(
        "v is very small compared with c «about 0.2 % of c», so γ ≈ 1 ✓"),
    "26M.2.HL.TZ2.6(c)": ms(
        "qvB = mv<sup>2</sup>/R so R = mv / qB ✓",
        "R = 1.67 × 10<sup>−27</sup> × 4.8 × 10<sup>5</sup> / (1.6 × 10<sup>−19</sup> × 0.14) = 3.6 × 10<sup>−2</sup> «m» ✓"),
    "26M.2.HL.TZ2.6(e)": ms(
        "d = 1 / 5200 cm = 1.92 × 10<sup>−6</sup> «m» and d sin θ = 2λ ✓",
        "sin θ<sub>1</sub> = 2 × 656.478 × 10<sup>−9</sup> / 1.92 × 10<sup>−6</sup> = 0.683, θ<sub>1</sub> = 43.1° ✓"),
    "26M.2.HL.TZ1.9(a)(i)": ms(
        "a red giant has a much larger radius ✓",
        "a lower surface temperature and a greater luminosity than the Sun ✓"),
    "26M.2.HL.TZ1.9(a)(ii)": ms(
        "a red giant is a later stage: it has left the main sequence «hydrogen in the core used up», while the Sun is "
        "still on the main sequence ✓"),
    "26M.2.HL.TZ1.9(b)(ii)": ms(
        "curve with V<sub>e</sub> positive everywhere ✓",
        "decreasing as 1/r, approaching zero for large r without touching the axis ✓"),
    "26M.2.HL.TZ1.9(b)(iii)": ms(
        "the «negative of the» electric field strength ✓"),
    "26M.2.HL.TZ1.9(c)(i)": ms(
        "very high temperature «about 10<sup>8</sup> K» and very high density / pressure ✓"),
    "26M.2.HL.TZ1.9(d)(i)": ms(
        "angular momentum is conserved: Iω = constant ✓",
        "I ∝ R<sup>2</sup>, so I is divided by 25<sup>2</sup> = 625 and ω is multiplied by 625 ✓",
        "f = 625 / 5.0 = 125 «revolutions per second» ≈ 100 ✓"),
    "26M.2.HL.TZ1.9(d)(ii)": ms(
        "E<sub>k</sub> = L<sup>2</sup> / 2I with L constant ✓",
        "I is divided by 625, so E<sub>k</sub> = 625 E<sub>0</sub> ✓"),
    "26M.2.HL.TZ1.9(d)(iii)": ms(
        "gravitational potential energy is transferred to rotational kinetic energy ✓",
        "gravitational potential energy is transferred to internal / thermal energy «the temperature increases» "
        "<em>OR</em> emitted as radiation ✓"),
    "26M.2.HL.TZ3.9(a)(i)": ms(
        "the minimum launch speed for an object to reach an infinite distance from the planet «with no further "
        "propulsion» ✓"),
    "26M.2.HL.TZ3.9(a)(ii)": ms(
        "energy conservation: ½v<sup>2</sup> − GM/R = ½v<sub>∞</sub><sup>2</sup>, and ½v<sub>esc</sub><sup>2</sup> = GM/R ✓",
        "v<sub>∞</sub><sup>2</sup> = 1400<sup>2</sup> − 1200<sup>2</sup> ✓",
        "v<sub>∞</sub> = 7.2 × 10<sup>2</sup> «m s<sup>−1</sup>» ✓"),
    "26M.2.HL.TZ3.9(a)(iii)": ms(
        "loss of kinetic energy per kg = gain of potential energy: ½(1100<sup>2</sup> − 1050<sup>2</sup>) = g × 2.15 × 10<sup>4</sup> ✓",
        "g = 2.5 «N kg<sup>−1</sup>» ✓"),
    "26M.2.HL.TZ3.9(b)(i)": ms(
        "v = √(2GM/R) with M = 40 × 2.0 × 10<sup>30</sup> = 8.0 × 10<sup>31</sup> «kg» ✓",
        "v = √(2 × 6.67 × 10<sup>−11</sup> × 8.0 × 10<sup>31</sup> / 1.15 × 10<sup>5</sup>) = 3.05 × 10<sup>8</sup> «m s<sup>−1</sup>» ✓"),
    "26M.2.HL.TZ3.9(b)(ii)": ms(
        "the escape speed is about the speed of light, so nothing, not even light, can escape ✓",
        "the body is a black hole «its radius is about the Schwarzschild radius» ✓"),
    "26M.2.HL.TZ3.9(c)(i)": ms("helium ✓"),
    "26M.2.HL.TZ3.9(c)(ii)": ms(
        "the outward radiation / gas pressure produced by fusion ✓",
        "balances the inward gravitational pressure «hydrostatic equilibrium» ✓"),
    "26M.2.HL.TZ3.9(d)(ii)": ms(
        "oxygen nuclei have a large charge «+8e each», so the electrostatic repulsion is very large ✓",
        "a very high core temperature / kinetic energy is needed, which only the strong gravitational compression of very "
        "massive stars produces ✓"),
    "26M.2.HL.TZ3.9(d)(iv)": ms(
        "it becomes a red supergiant «fusing heavier elements up to iron» ✓",
        "it explodes as a supernova and leaves a black hole «possibly a neutron star» ✓"),
})

STATEMENTS = {
    # 26M.2.HL.TZ2.6
    "26M.2.HL.TZ2.6(a)": "Show that the velocity v of the proton is about 5 × 10<sup>5</sup> m s<sup>−1</sup>.",
    "26M.2.HL.TZ2.6(b)": "Explain why relativistic effects are negligible.",
    "26M.2.HL.TZ2.6(c)": "Calculate R.",
    "26M.2.HL.TZ2.6(d)": "Explain how this accounts for the existence of isotopes.",
    "26M.2.HL.TZ2.6(e)": "Determine θ<sub>1</sub>.",
    # 26M.2.HL.TZ2.7
    "26M.2.HL.TZ2.7(a)": "Identify the type of decay.",
    "26M.2.HL.TZ2.7(b)": "Explain why the energy spectrum of this type of decay led scientists to postulate the existence "
                         "of the neutrino.",
    "26M.2.HL.TZ2.7(c)": "Determine, in years, the age of the rock.",
    "26M.2.HL.TZ2.7(d)(i)": "A feature of this graph justifies the prediction of the short range of the strong nuclear "
                            "force. Identify this feature.",
    "26M.2.HL.TZ2.7(d)(ii)": "The nuclear mass of <sup>87</sup><sub>37</sub>Rb is 86.89 u. Calculate, in MeV, the binding "
                             "energy per nucleon of Rb-87.",
    # 26M.2.HL.TZ1.9
    "26M.2.HL.TZ1.9(a)(i)": "Outline the differences between a red giant star and the Sun, with reference to their "
                            "physical properties.",
    "26M.2.HL.TZ1.9(a)(ii)": "Outline the differences between a red giant star and the Sun, with reference to their "
                             "evolutionary stage.",
    "26M.2.HL.TZ1.9(b)(i)": "Calculate the energy released in the reaction.",
    "26M.2.HL.TZ1.9(b)(ii)": "Sketch a graph to show how the electric potential V<sub>e</sub>, due to a Be-8 nucleus, "
                             "varies with distance r from the nucleus. Assume that the nucleus is a point particle.",
    "26M.2.HL.TZ1.9(b)(iii)": "State the quantity represented by the gradient of the graph.",
    "26M.2.HL.TZ1.9(b)(iv)": "Estimate, in MeV, the minimum combined initial kinetic energy of the particles necessary for "
                             "the fusion reaction to take place.",
    "26M.2.HL.TZ1.9(c)(i)": "State the conditions in the centre of a star necessary for the fusion reaction to take place.",
    "26M.2.HL.TZ1.9(c)(ii)": "Suggest, with reference to the nuclear half-life of Be-8, why these conditions must be met.",
    "26M.2.HL.TZ1.9(d)(i)": "Show that the collapsed neutron star rotates at a rate of about 100 revolutions per second. "
                            "Assume that no external torque acts on the star during the collapse.",
    "26M.2.HL.TZ1.9(d)(ii)": "Determine, in terms of E<sub>0</sub>, the final rotational kinetic energy of the neutron star.",
    "26M.2.HL.TZ1.9(d)(iii)": "Identify two energy changes that take place during the collapse of the star.",
    # 26M.2.HL.TZ3.9
    "26M.2.HL.TZ3.9(a)(i)": "State what is meant by escape speed.",
    "26M.2.HL.TZ3.9(a)(ii)": "Determine the speed of the projectile at a very large distance from the planet.",
    "26M.2.HL.TZ3.9(a)(iii)": "The speed of the projectile decreases from 1.10 × 10<sup>3</sup> m s<sup>−1</sup> at P to "
                              "1.05 × 10<sup>3</sup> m s<sup>−1</sup> at Q. The distance PQ is 2.15 × 10<sup>4</sup> m. "
                              "Determine the average gravitational field strength between P and Q.",
    "26M.2.HL.TZ3.9(b)(i)": "A celestial body has a mass of 40 solar masses (solar mass 2.0 × 10<sup>30</sup> kg) and a "
                            "radius of 1.15 × 10<sup>5</sup> m. Show that the escape speed at its surface is about "
                            "3 × 10<sup>8</sup> m s<sup>−1</sup>.",
    "26M.2.HL.TZ3.9(b)(ii)": "Outline the significance of the result in (b)(i).",
    "26M.2.HL.TZ3.9(c)(i)": "State the main element produced in fusion reactions in main sequence stars.",
    "26M.2.HL.TZ3.9(c)(ii)": "Describe how main sequence stars maintain equilibrium.",
    "26M.2.HL.TZ3.9(d)(i)": "Atomic masses: <sup>16</sup><sub>8</sub>O = 15.9949 u; <sup>28</sup><sub>14</sub>Si = 27.9769 u; "
                            "<sup>4</sup><sub>2</sub>He = 4.0026 u. Calculate, in MeV, the energy released in this reaction.",
    "26M.2.HL.TZ3.9(d)(ii)": "Explain why this reaction can only happen in very massive stars.",
    "26M.2.HL.TZ3.9(d)(iii)": "Suggest why nuclear fusion reactions will not produce any elements heavier than iron.",
    "26M.2.HL.TZ3.9(d)(iv)": "Outline the likely evolution of λ Cephei.",
    # 26M.2.HL.TZ3.7
    "26M.2.HL.TZ3.7(a)": "Calculate the proton number of the nucleus.",
    "26M.2.HL.TZ3.7(b)(i)": "The nucleon number of the nucleus is 58. Show that d ≈ 3.5R where R is the radius of the nucleus.",
    "26M.2.HL.TZ3.7(b)(ii)": "State and explain whether d will change when the nucleus is replaced by one of its isotopes.",
    "26M.2.HL.TZ3.7(c)(i)": "Suggest why deviations from Rutherford scattering are expected as the kinetic energy of the "
                            "alpha particle increases.",
    "26M.2.HL.TZ3.7(c)(ii)": "Deviations will appear when d ≈ R. Estimate the initial kinetic energy of the alpha particle "
                             "for which this happens.",
    # 26M.2.HL.TZ1.3
    "26M.2.HL.TZ1.3(a)": "Explain, with reference to energy levels, the formation of the absorption spectrum of a gas.",
    "26M.2.HL.TZ1.3(b)": "Calculate, in eV, the energy difference E<sub>2</sub> − E<sub>1</sub>.",
}
