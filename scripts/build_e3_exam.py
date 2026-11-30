#!/usr/bin/env python3
"""Sujets d'entraînement W4ss Academy sur E.3 Radioactive decay : Paper 1A et Paper 2 dans le même sujet, 30 minutes.

Usage :
    python3 scripts/build_e3_exam.py            # tous les sujets (ou ajouter le numéro : 2)
    node scripts/print_pdf.cjs exams/w4ss-e3-test-2.html exams/W4ss_Academy_Physics_E3_Test_2.pdf

Même format que les sujets B.4 (build_b4_exam.py) : 20 points par sujet. Les questions viennent de
data/e3.js (import_index.py) ; seuls des QCM sans figure, avec une méthode rédigée (e3_content.py), et des
questions Paper 2 complètes (introduction de la source ou rédigée dans e3_content.py) sont utilisés.
Aucun QCM ni aucune partie ne sert dans deux sujets.
"""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_exam import OUT, ROOT, SITE, clean, load_js, p2_section, page_markscheme, page_test  # noqa: E402
from e3_content import METHODS, STEMS  # noqa: E402

TITLE = "E.3 Radioactive decay"
CU64 = ("<p>A pure sample of copper-64 has a mass of 28 mg. The decay constant of copper-64 is "
        "5.5 × 10<sup>−2</sup> hour<sup>−1</sup>.</p>")


def stem(qid, **extra):
    return dict(intro=STEMS[qid]["intro"], note=STEMS[qid]["note"], **extra)


PAPERS = {
    1: dict(code="W4SS–PHY–E3–01",
            qcm=["23M.1A.SL.TZ1.1", "19M.1A.SL.TZ1.26", "19N.1A.SL.TZ0.26", "19M.1A.HL.TZ1.39",
                 "21N.1A.SL.TZ0.25", "22M.1A.HL.TZ1.40"],
            p2=[("19N.2.SL.TZ0.7", ["a", "bi", "bii"]),
                ("EXE.2.SL.TZ0.19", ["a", "b", "c"])]),
    2: dict(code="W4SS–PHY–E3–02",
            qcm=["22N.1A.SL.TZ0.21", "23M.1A.SL.TZ2.24", "21M.1A.HL.TZ1.40", "21N.1A.SL.TZ0.24",
                 "22M.1A.SL.TZ1.26", "21M.1A.HL.TZ2.20", "SPM.1A.HL.TZ0.36"],
            p2=[("22N.2.HL.TZ0.6", ["a", "bi", "bii", "biii", "c"], stem("22N.2.HL.TZ0.6"))]),
    3: dict(code="W4SS–PHY–E3–03",
            qcm=["23M.1A.HL.TZ1.39", "19N.1A.SL.TZ0.21", "19N.1A.SL.TZ0.19", "22M.1A.SL.TZ1.25",
                 "22M.1A.HL.TZ2.38", "SPM.1A.SL.TZ0.23", "19M.1A.SL.TZ1.27", "20N.1A.SL.TZ0.24"],
            # (c)(i) et (c)(ii) seules : elles deviennent (a) et (b), avec les données du cuivre 64
            p2=[("19M.2.HL.TZ2.11", ["ci", "cii"], dict(intro=CU64, relabel={"ci": "a", "cii": "b"})),
                ("EXE.2.SL.TZ0.18", ["a", "b", "c"], stem("EXE.2.SL.TZ0.18"))]),
}
INTRO = ("This practice test was put together by W4ss Academy for internal class use. The questions are taken "
         "from the IB DP Physics Questionbank (first assessment 2025), topic E.3 Radioactive decay. Where the "
         "introduction of a Paper 2 question is missing from the source, W4ss Academy wrote it using only the data "
         "of the official markscheme, so that the markscheme still applies. The answers of the multiple-choice "
         "questions marked “answer by W4ss Academy” are not in the source and were worked out by W4ss Academy. "
         "The questions remain the property of the International Baccalaureate Organization and must not be "
         "published or sold.")


def build(num, sub):
    paper = PAPERS[num]
    qcm = {q["id"]: q for q in sub["p1a"]}
    p2_by_id = {q["id"]: q for q in sub["p2"]}
    blocks, keys, sources = [], [], []
    for n, qid in enumerate(paper["qcm"], 1):
        q = qcm[qid]
        assert "<img" not in q["q"], f"{qid} : QCM avec figure"
        blocks.append(f'<div class="blk" data-kind="p1a"><div class="qn"><span class="num">{n}.</span>'
                      f'<div class="qbody">{clean(q["q"])}<div class="options"></div></div></div></div>')
        answer, steps = METHODS[qid]
        assert answer == q["answer"], qid
        keys.append((n, {"correct_option": answer}, {"steps": steps}))
        sources.append((f"Paper 1A — question {n}", qid + (" — answer by W4ss Academy" if q.get("w4ss") else "")))
    p2_blocks, ms, total = p2_section(paper["p2"], p2_by_id, sources)
    marks = (len(blocks), total)
    assert sum(marks) == 20, marks

    today = date.today()
    ctx = dict(code=paper["code"], number=num, title=TITLE, site=SITE, level="Higher level",
               date=f"{today.day} {today.strftime('%B %Y')}", year=today.year)
    suffix = "" if num == 1 else f"-{num}"
    os.makedirs(OUT, exist_ok=True)
    for name, content in (
            (f"w4ss-e3-test{suffix}.html",
             page_test(ctx, blocks, p2_blocks, sources, marks=marks, intro=INTRO,
                       title="W4ss Academy — Physics E.3 practice test")),
            (f"w4ss-e3-markscheme{suffix}.html",
             page_markscheme(ctx, keys, ms, total=sum(marks), title="W4ss Academy — Physics E.3 markscheme"))):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
        print("exams/" + name)
    print(f"sujet {num} : {marks[0]} QCM + {marks[1]} points de Paper 2")


def check_no_overlap():
    seen = {}
    for num, paper in PAPERS.items():
        for item in paper["qcm"] + [f"{spec[0]} ({k})" for spec in paper["p2"] for k in spec[1]]:
            assert item not in seen, f"{item} est dans les sujets {seen[item]} et {num}"
            seen[item] = num
    # SPM.1A.HL.TZ0.36 et SPM.1A.SL.TZ0.24 sont la même question
    assert not {"SPM.1A.HL.TZ0.36", "SPM.1A.SL.TZ0.24"} <= set(seen)


if __name__ == "__main__":
    check_no_overlap()
    sub = load_js(os.path.join(ROOT, "data", "e3.js"))
    for num in ([int(sys.argv[1])] if len(sys.argv) > 1 else sorted(PAPERS)):
        build(num, sub)
