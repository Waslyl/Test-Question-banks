#!/usr/bin/env python3
"""Sujets Paper 2 de 30 minutes avec les questions des sujets HL 2024, 2025 et 2026 (pages E.1 et E.3).

Usage :
    python3 scripts/build_annales_exam.py            # tous les sujets (ou ajouter le numéro : 3)
    node scripts/print_pdf.cjs exams/w4ss-e1e3-p2-3.html exams/W4ss_Academy_Physics_E1_E3_Paper2_3.pdf

Les questions viennent de data/e1.js et data/e3.js (import_annales.py) : chaque question est donnée en entier
par l'export, avec ses pages originales. Le sujet reprend donc ces pages telles quelles (énoncé, figures et
cadres de réponse du sujet IB), après une couverture W4ss ; chaque page porte le numéro de la question dans le
sujet W4ss et sa référence. Le corrigé donne la solution W4ss de chaque partie (pas le markscheme officiel).

Les 19 questions sont toutes utilisées, une seule fois : six sujets de deux ou trois questions (E.1 et E.3
mêlés, 21 à 22 points) et cinq sujets d'une seule question de 20 points (questions sur les étoiles, E.5
surtout, avec une ou deux parties E.1 ou E.3).
"""
import os
import re
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_exam import OUT, ROOT, SITE, cover, load_js, marks_of, page_markscheme, shell, sources_page  # noqa: E402

TITLE = "E.1 Structure of the atom and E.3 Radioactive decay"
PAPERS = {
    1: ["25M.2.HL.TZ3.5", "24M.2.HL.TZ2.10"],                      # radium, Geiger–Marsden ; Bohr
    2: ["25N.2.HL.TZ1.6", "26M.2.HL.TZ3.7"],                       # potassium-40 ; distance d'approche
    3: ["24N.2.HL.TZ0.6", "24M.2.HL.TZ1.6"],                       # xénon ; tritium et fusion
    4: ["25M.2.HL.TZ3.4", "24M.2.HL.TZ2.6"],                       # son et Doppler ; particules et thorium
    5: ["25M.2.HL.TZ1.3", "26M.2.HL.TZ2.6", "26M.2.HL.TZ1.3"],     # Rutherford, or 198 ; proton ; spectre d'absorption
    6: ["26M.2.HL.TZ2.7", "25N.2.HL.TZ3.4", "25N.2.HL.TZ3.1"],     # rubidium ; bismuth ; niveaux de l'hydrogène
    7: ["25M.2.HL.TZ1.8"],                                         # effet de serre, Soleil, Antares
    8: ["25M.2.HL.TZ2.7"],                                         # le Soleil sur la séquence principale
    9: ["25N.2.HL.TZ1.7"],                                         # Star A
    10: ["26M.2.HL.TZ1.9"],                                        # géante rouge, Be-8, étoile à neutrons
    11: ["26M.2.HL.TZ3.9"],                                        # vitesse de libération, λ Cephei
}
INTRO = ("This practice paper was put together by W4ss Academy for internal class use. The questions are taken from "
         "the IB DP Physics HL examinations of May 2024, November 2024, May 2025, November 2025 and May 2026, and are "
         "reproduced as printed, with their original question numbers. Some parts belong to other topics of the "
         "course; they are kept so that each question is complete. The markscheme is a worked solution by W4ss "
         "Academy, not the official IB markscheme. The questions remain the property of the International "
         "Baccalaureate Organization and must not be published or sold.")
NOTE = re.compile(r'<p class="w4ss-note">.*?</p>', re.S)
EXTRA_CSS = """<style>
.page.orig img.orig-img { position: absolute; top: 21mm; left: 16mm; width: 178mm; }
.page.orig .qlabel { position: absolute; bottom: 9mm; left: 20mm; font-size: 8.5pt; font-weight: 700; }
</style>"""


def questions():
    """Questions Paper 2 entières des annales, depuis les pages E.1 et E.3 (une question peut être dans les deux)."""
    out = {}
    for slug in ("e1", "e3"):
        for q in load_js(os.path.join(ROOT, "data", f"{slug}.js"))["p2"]:
            if 'class="original-pages"' in q["parts"][0]["pre"]:
                out.setdefault(q["id"], q)
    return out


def build(num, by_id):
    ids = PAPERS[num]
    pages, ms, sources, total = [], [], [], 0
    for n, qid in enumerate(ids, 1):
        q = by_id[qid]
        imgs = re.findall(r'<img [^>]*class="original-page"[^>]*>', q["parts"][0]["pre"])
        assert imgs, qid
        label = f"Question {n} — {qid} (printed as question {q['num']})"
        for i, img in enumerate(imgs):
            img = img.replace('class="original-page"', 'class="orig-img"')
            cont = "" if i == 0 else " (continued)"
            pages.append(f'<section class="page orig"><div class="hdr"><span class="pn"></span><span class="code"></span>'
                         f'</div><div class="qlabel">{label}{cont}</div>{img}</section>')
        for p in q["parts"]:
            m = marks_of(p["q"])
            total += m
            ms.append((n, p["label"], m, NOTE.sub("", p["ms"])))
        sources.append((f"Paper 2 — question {n}", f"{qid}, question {q['num']} ({q['marks']} marks)"))
    assert total == sum(by_id[i]["marks"] for i in ids)

    today = date.today()
    code = f"W4SS–PHY–E1E3–P2–{num:02d}"
    ctx = dict(code=code, number=num, title=TITLE, site=SITE, level="Higher level", series="practice paper",
               date=f"{today.day} {today.strftime('%B %Y')}", year=today.year)
    instructions = [
        "Write your name in the boxes above.",
        "Do not open this examination paper until instructed to do so.",
        "Answer all questions.",
        "Answers must be written within the answer boxes provided.",
        "A calculator is required for this paper.",
        "A clean copy of the <b>physics data booklet</b> is required for this paper.",
        "The questions are reproduced as printed in the IB examination, with their original numbers: the label at "
        "the top of each page gives the question number in this paper.",
        f"The maximum mark for this examination paper is <b>[{total} marks]</b>.",
    ]
    test = shell(ctx, f"W4ss Academy — Physics E.1 and E.3 Paper 2 ({num})",
                 cover(ctx, "Paper 2", instructions, "30 minutes") + "".join(pages) + sources_page(sources, intro=INTRO))
    ms_instr = [
        "This markscheme is for teachers and for self-assessment after the test.",
        "These are <b>worked solutions by W4ss Academy</b>: the official IB markscheme of these questions is not "
        "available. Award one mark per ✓ and accept equivalent answers (OWTTE).",
        "Questions are numbered as in this paper; the parts keep their original labels.",
        f"Total: <b>[{total} marks]</b>.",
    ]
    mark = page_markscheme(ctx, [], ms, instructions=ms_instr, duration="Paper 2", total=total,
                           title=f"W4ss Academy — Physics E.1 and E.3 Paper 2 ({num}) markscheme")
    os.makedirs(OUT, exist_ok=True)
    for name, content in ((f"w4ss-e1e3-p2-{num}.html", test), (f"w4ss-e1e3-p2-{num}-markscheme.html", mark)):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content.replace("</head>", EXTRA_CSS + "</head>", 1))
        print("exams/" + name)
    print(f"sujet {num} : {' + '.join(ids)} — {total} points")


def check(by_id):
    used = [qid for ids in PAPERS.values() for qid in ids]
    assert len(used) == len(set(used)), "question utilisée deux fois"
    missing = set(by_id) - set(used)
    assert not missing, f"questions non utilisées : {sorted(missing)}"


if __name__ == "__main__":
    by_id = questions()
    check(by_id)
    for num in ([int(sys.argv[1])] if len(sys.argv) > 1 else sorted(PAPERS)):
        build(num, by_id)
