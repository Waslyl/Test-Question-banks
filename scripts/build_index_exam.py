#!/usr/bin/env python3
"""Sujets Paper 2 de 30 minutes avec les questions complètes d'avant 2024 des pages E.1 et E.3.

Usage :
    python3 scripts/build_index_exam.py            # tous les sujets (ou ajouter le numéro : 2)
    node scripts/print_pdf.cjs exams/w4ss-e1e3-qb-2.html exams/W4ss_Academy_Physics_E1_E3_QB_Paper2_2.pdf

Questions données en entier par data/e1.js et data/e3.js (import_index.py, liste FULL) : introduction de la
source, ou rédigée par W4ss Academy à partir du markscheme (STEMS de e3_content.py). Le corrigé est le
markscheme officiel. Plusieurs de ces questions servent déjà dans les sujets E.3 (build_e3_exam.py).
22N.2.SL.TZ0.6 n'est pas reprise : c'est la version SL de 22N.2.HL.TZ0.6, avec les mêmes parties sauf (b)(iii).
"""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_exam import OUT, ROOT, SITE, cover, load_js, p2_section, page_markscheme, shell, sources_page  # noqa: E402
from e3_content import STEMS  # noqa: E402

TITLE = "E.1 Structure of the atom and E.3 Radioactive decay"


def stem(qid):
    return dict(intro=STEMS[qid]["intro"], note=STEMS[qid]["note"])


PAPERS = {
    1: [("22N.2.HL.TZ0.6", ["a", "bi", "bii", "biii", "c"], stem("22N.2.HL.TZ0.6")),     # polonium 210
        ("EXE.2.SL.TZ0.19", ["a", "b", "c"])],                                          # fission
    2: [("19M.2.HL.TZ2.11", ["a", "bi", "bii", "ci", "cii"]),                           # carbone 12, cuivre 64
        ("19N.2.SL.TZ0.7", ["a", "bi", "bii"])],                                        # uranium 238
    3: [("20N.2.HL.TZ0.10", ["a", "bi", "bii", "biii", "c"]),                           # diffraction d'électrons
        ("EXE.2.SL.TZ0.18", ["a", "b", "c"], stem("EXE.2.SL.TZ0.18"))],                 # centrale nucléaire
}
INTRO = ("This practice paper was put together by W4ss Academy for internal class use. The questions are taken from "
         "the IB DP Physics Questionbank (first assessment 2025), topics E.1 Structure of the atom and E.3 Radioactive "
         "decay. Where the introduction of a question is missing from the source, W4ss Academy wrote it using only the "
         "data of the official markscheme, so that the markscheme still applies. The questions remain the property of "
         "the International Baccalaureate Organization and must not be published or sold.")


def questions():
    out = {}
    for slug in ("e1", "e3"):
        for q in load_js(os.path.join(ROOT, "data", f"{slug}.js"))["p2"]:
            out.setdefault(q["id"], q)
    return out


def build(num, by_id):
    sources = []
    blocks, ms, total = p2_section(PAPERS[num], by_id, sources)
    blocks[0] = blocks[0].replace('data-kind="p2"', 'data-kind="p2" data-newpage', 1)
    today = date.today()
    code = f"W4SS–PHY–E1E3–QB–{num:02d}"
    ctx = dict(code=code, number=num, title=TITLE, site=SITE, level="Higher level", series="practice paper",
               date=f"{today.day} {today.strftime('%B %Y')}", year=today.year)
    instructions = [
        "Write your name in the boxes above.",
        "Do not open this examination paper until instructed to do so.",
        "Answer all questions.",
        "Answers must be written within the answer boxes provided.",
        "A calculator is required for this paper.",
        "A clean copy of the <b>physics data booklet</b> is required for this paper.",
        f"The maximum mark for this examination paper is <b>[{total} marks]</b>.",
    ]
    test = shell(ctx, f"W4ss Academy — Physics E.1 and E.3 Paper 2 (Questionbank {num})",
                 cover(ctx, "Paper 2", instructions, "30 minutes") + "".join(blocks) + sources_page(sources, intro=INTRO))
    ms_instr = [
        "This markscheme is for teachers and for self-assessment after the test.",
        "It is the official markscheme of each question. Award one mark per ✓ and accept equivalent answers (OWTTE).",
        f"Total: <b>[{total} marks]</b>.",
    ]
    mark = page_markscheme(ctx, [], ms, instructions=ms_instr, duration="Paper 2", total=total,
                           title=f"W4ss Academy — Physics E.1 and E.3 Paper 2 (Questionbank {num}) markscheme")
    os.makedirs(OUT, exist_ok=True)
    for name, content in ((f"w4ss-e1e3-qb-{num}.html", test), (f"w4ss-e1e3-qb-{num}-markscheme.html", mark)):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
        print("exams/" + name)
    print(f"sujet {num} : {' + '.join(s[0] for s in PAPERS[num])} — {total} points")


if __name__ == "__main__":
    by_id = questions()
    used = [s[0] for specs in PAPERS.values() for s in specs]
    assert len(used) == len(set(used))
    for num in ([int(sys.argv[1])] if len(sys.argv) > 1 else sorted(PAPERS)):
        build(num, by_id)
