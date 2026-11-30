#!/usr/bin/env python3
"""Ajoute les questions des sujets HL d'une année (2024, 2025…) à la page d'un sous-thème (data/<sous-thème>.js).

Usage :
    python3 -I scripts/import_annales.py questions_E3_2024.json   # contenu de scripts/content_2024.py
    python3 -I scripts/import_annales.py questions_E1_2025.json   # contenu de scripts/content_2025.py

L'export donne l'énoncé complet (figures en PNG) et la réponse officielle des QCM, mais pas le corrigé des
questions Paper 2 : les méthodes des QCM et les solutions du Paper 2 viennent de scripts/content_<année>.py,
et les solutions sont affichées comme rédigées par W4ss Academy. Quand le module de contenu a
QCM_IMAGE_ONLY = True (2025 : texte des QCM tiré de la couche texte du PDF, abîmé), le QCM est affiché par
l'image de l'original seule. Les questions de la même année déjà présentes dans le fichier sont remplacées ;
les autres (autres années, export de l'index) ne sont pas touchées.
"""
import importlib
import json
import os
import re
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_exam import load_js  # noqa: E402
from build_subtopic import display, norm, sort_key  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = ('<p class="w4ss-note">Worked solution by W4ss Academy: the official markscheme of this question is not '
        'in the source.</p>')


PAGES_NOTE = ('<p class="w4ss-note">Original pages of the question, with every part and its answer boxes. Each part '
              'is listed below with its chapter and a worked solution by W4ss Academy.</p>')


def ol(steps):
    return "<ol>" + "".join(f"<li>{s}</li>" for s in steps) + "</ol>"


def is_annales(q):
    """Question d'un sujet ajouté par ce script (sessions 2024 et suivantes)."""
    return q["session"][:2].isdigit() and int(q["session"][:2]) >= 24


def qcm_html(q, C):
    if getattr(C, "QCM_IMAGE_ONLY", False):
        imgs = [f'<img src="{i["src"]}" alt="{i.get("alt", "")}" class="qcm-original">' for i in q["images"]]
        assert imgs, f"{q['id']} : pas d'image"
        return "".join(imgs)
    return q["question_html"]


def complete_question(q, code, C):
    """Question Paper 2 donnée en entier (export mis à jour) : pages originales en tête, puis chaque partie avec
    sa consigne (STATEMENTS), son chapitre et la solution W4ss. Toutes les parties sont gardées, même celles
    d'un autre chapitre ; seules celles du chapitre de la page comptent comme parties du sous-thème."""
    session, _, level, tz, num = q["id"].split(".")
    pages = "".join(f'<img src="{i["src"]}" alt="{i.get("alt", "")}" class="original-page">' for i in q["images"])
    parts, hits = [], []
    for sp in q["subparts"]:
        pid = q["id"] + sp["question_number"][len(num):]                 # « 6(a)(i) » -> « 24N.2.HL.TZ0.6(a)(i) »
        k = norm(sp["question_number"][len(num):])
        other = sp["topic_label"].split(" — ")[0]
        if sp["in_current_topic"]:
            hits.append(k)
        parts.append(OrderedDict(
            label=display(k), key=k, subtopics=[code] if sp["in_current_topic"] else [other], pre="",
            q=f"<p>{C.STATEMENTS[pid]}</p>" + marks_div(sp["marks"]), ms=NOTE + C.SOLUTIONS[pid], er=""))
    parts[0]["pre"] = PAGES_NOTE + f'<div class="original-pages">{pages}</div>'
    assert sum(sp["marks"] for sp in q["subparts"]) == q["marks"], q["id"]
    return OrderedDict(id=q["id"], session=session, level=level, tz=tz, num=num, hits=hits, marks=q["marks"],
                       parts=parts, aliases=[], complete=True)


def marks_div(n):
    return f'<div class="qc_marks_available"><p>[{n}]</p></div>'


def main(path):
    export = json.load(open(path, encoding="utf-8"))
    year = export["source"]["year"]
    C = importlib.import_module(f"content_{year}")
    sessions = (f"{year % 100}M", f"{year % 100}N")
    code = export["source"]["section"].split()[0]                # « E.3 »
    title = export["source"]["section"][len(code) + 1:]
    target = os.path.join(ROOT, "data", code.lower().replace(".", "") + ".js")
    if os.path.exists(target):
        sub = load_js(target)
        sub["p1a"] = [q for q in sub["p1a"] if q["session"] not in sessions]
        sub["p2"] = [q for q in sub["p2"] if q["session"] not in sessions]
    else:
        sub = OrderedDict(code=code, title=title, source="", p1a=[], p2=[])
    sources = sub.pop("sources_annales", None) or {}
    if "source_2024" in sub:                                     # ancien nom de la clé
        sources["2024"] = sub.pop("source_2024")
    sources[str(year)] = os.path.basename(path)
    sub["sources_annales"] = OrderedDict(sorted(sources.items()))

    # ---------- QCM ----------
    p1a = []
    for q in (x for x in export["questions"] if x["type"] == "qcm"):
        answer, steps = C.METHODS[q["id"]]
        assert answer == q["correct_option"], f"{q['id']} : réponse {q['correct_option']} ≠ méthode {answer}"
        p1a.append(OrderedDict(id=q["id"], key=q["id"], tag=C.TAGS[q["subtopic"]], session=q["session"],
                               level=q["source_level"], tz=q["time_zone"], num=q["question_number"],
                               topics=[code[0]], subtopics=[code], answer=answer, q=qcm_html(q, C), ms="",
                               er="", method=ol(steps)))

    # ---------- Paper 2 : parties regroupées par question ----------
    groups = OrderedDict()
    p2 = []
    for q in (x for x in export["questions"] if x["type"] != "qcm" and x.get("subparts")):
        p2.append(complete_question(q, code, C))
    for q in (x for x in export["questions"] if x["type"] != "qcm" and not x.get("subparts")):
        parent, label = re.match(r"(\w+\.2\.\w+\.TZ\d\.\d+)(.*)$", q["id"]).groups()
        groups.setdefault(parent, []).append((norm(label), q))
    for parent, items in groups.items():
        session, _, level, tz, num = parent.split(".")
        items.sort(key=lambda kv: sort_key(kv[0]))
        parts, seen_p, seen_img = [], set(), set()
        for k, q in items:
            h = q["question_html"]
            # contexte et figure déjà donnés dans une partie précédente : on ne les répète pas
            first = re.match(r"\s*(<p>.*?</p>)", h, re.S)
            ctx = re.match(r"\s*<p>(.*?)<br>\s*<br>", h, re.S)          # 2025 et après : « contexte<br><br>question »
            if first and first.group(1) in seen_p and h.count("<p>") > 1:
                h = h[first.end():]
            elif first:
                seen_p.add(first.group(1))
            if ctx and ctx.group(1) in seen_p:
                h = "<p>" + h[ctx.end():]
            elif ctx:
                seen_p.add(ctx.group(1))
            for img in re.findall(r'<img src="[^"]+"[^>]*>', h):
                if img in seen_img:
                    h = h.replace(img, "")
                seen_img.add(img)
            parts.append(OrderedDict(label=display(k), key=k, subtopics=[code], pre="",
                                     q=h + marks_div(q["marks"]), ms=NOTE + C.SOLUTIONS[q["id"]], er=""))
        p2.append(OrderedDict(id=parent, session=session, level=level, tz=tz, num=num,
                              hits=[p["key"] for p in parts], marks=sum(q["marks"] for _, q in items), parts=parts,
                              aliases=[], complete=True))
    missing = [q["id"] for q in export["questions"] if q["id"] not in C.METHODS and q["id"] not in C.SOLUTIONS
               and not q.get("subparts")]
    assert not missing, f"sans méthode ni solution : {missing}"

    # annales en tête, de la plus récente à la plus ancienne, puis les questions de l'export de l'index
    def order(items):
        recent = sorted((q for q in items if is_annales(q)), key=lambda q: q["session"][:2], reverse=True)
        return recent + [q for q in items if not is_annales(q)]
    sub["p1a"] = order(p1a + sub["p1a"])
    sub["p2"] = order(p2 + sub["p2"])
    with open(target, "w", encoding="utf-8") as f:
        f.write("window.QB_SUB = ")
        json.dump(sub, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
    print(f"{os.path.basename(target)} : +{len(p1a)} QCM et +{len(p2)} questions Paper 2 de {year} "
          f"({len(sub['p1a'])} QCM et {len(sub['p2'])} questions Paper 2 en tout)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
