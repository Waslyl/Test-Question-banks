#!/usr/bin/env python3
"""Ajoute les questions des sujets HL 2024 à la page d'un sous-thème (data/<sous-thème>.js).

Usage :
    python3 -I scripts/import_2024.py questions_E3_2024.json     # garde les questions de import_index.py
    python3 -I scripts/import_2024.py questions_E1_2024.json     # crée data/e1.js

L'export donne l'énoncé complet (figures en PNG) et la réponse officielle des QCM, mais pas le corrigé des
questions Paper 2 : les méthodes des QCM et les solutions du Paper 2 viennent de scripts/content_2024.py,
et les solutions sont affichées comme rédigées par W4ss Academy. Les questions 2024 déjà présentes dans le
fichier sont remplacées ; les autres questions ne sont pas touchées.
"""
import json
import os
import re
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_exam import load_js  # noqa: E402
from build_subtopic import display, norm, sort_key  # noqa: E402
from content_2024 import METHODS, SOLUTIONS, TAGS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SESSIONS = ("24M", "24N")
NOTE = ('<p class="w4ss-note">Worked solution by W4ss Academy: the official markscheme of this question is not '
        'in the source.</p>')


def ol(steps):
    return "<ol>" + "".join(f"<li>{s}</li>" for s in steps) + "</ol>"


def marks_div(n):
    return f'<div class="qc_marks_available"><p>[{n}]</p></div>'


def main(path):
    export = json.load(open(path, encoding="utf-8"))
    code = export["source"]["section"].split()[0]                # « E.3 »
    title = export["source"]["section"][len(code) + 1:]
    target = os.path.join(ROOT, "data", code.lower().replace(".", "") + ".js")
    if os.path.exists(target):
        sub = load_js(target)
        sub["p1a"] = [q for q in sub["p1a"] if q["session"] not in SESSIONS]
        sub["p2"] = [q for q in sub["p2"] if q["session"] not in SESSIONS]
    else:
        sub = OrderedDict(code=code, title=title, source="", p1a=[], p2=[])
    sub["source_2024"] = os.path.basename(path)

    # ---------- QCM ----------
    p1a = []
    for q in (x for x in export["questions"] if x["type"] == "qcm"):
        answer, steps = METHODS[q["id"]]
        assert answer == q["correct_option"], f"{q['id']} : réponse {q['correct_option']} ≠ méthode {answer}"
        p1a.append(OrderedDict(id=q["id"], key=q["id"], tag=TAGS[q["subtopic"]], session=q["session"],
                               level=q["source_level"], tz=q["time_zone"], num=q["question_number"],
                               topics=[code[0]], subtopics=[code], answer=answer, q=q["question_html"], ms="",
                               er="", method=ol(steps)))

    # ---------- Paper 2 : parties regroupées par question ----------
    groups = OrderedDict()
    for q in (x for x in export["questions"] if x["type"] != "qcm"):
        parent, label = re.match(r"(\w+\.2\.\w+\.TZ\d\.\d+)(.*)$", q["id"]).groups()
        groups.setdefault(parent, []).append((norm(label), q))
    p2 = []
    for parent, items in groups.items():
        session, _, level, tz, num = parent.split(".")
        items.sort(key=lambda kv: sort_key(kv[0]))
        parts, seen_p, seen_img = [], set(), set()
        for k, q in items:
            h = q["question_html"]
            # contexte et figure déjà donnés dans une partie précédente : on ne les répète pas
            first = re.match(r"\s*(<p>.*?</p>)", h, re.S)
            if first and first.group(1) in seen_p and h.count("<p>") > 1:
                h = h[first.end():]
            elif first:
                seen_p.add(first.group(1))
            for img in re.findall(r'<img src="[^"]+"[^>]*>', h):
                if img in seen_img:
                    h = h.replace(img, "")
                seen_img.add(img)
            parts.append(OrderedDict(label=display(k), key=k, subtopics=[code], pre="",
                                     q=h + marks_div(q["marks"]), ms=NOTE + SOLUTIONS[q["id"]], er=""))
        p2.append(OrderedDict(id=parent, session=session, level=level, tz=tz, num=num,
                              hits=[p["key"] for p in parts], marks=sum(q["marks"] for _, q in items), parts=parts,
                              aliases=[], complete=True))
    missing = [q["id"] for q in export["questions"] if q["id"] not in METHODS and q["id"] not in SOLUTIONS]
    assert not missing, f"sans méthode ni solution : {missing}"

    sub["p1a"] = p1a + sub["p1a"]
    sub["p2"] = p2 + sub["p2"]
    with open(target, "w", encoding="utf-8") as f:
        f.write("window.QB_SUB = ")
        json.dump(sub, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
    print(f"{os.path.basename(target)} : +{len(p1a)} QCM et +{len(p2)} questions Paper 2 de 2024 "
          f"({len(sub['p1a'])} QCM et {len(sub['p2'])} questions Paper 2 en tout)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
