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
