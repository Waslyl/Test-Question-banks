#!/usr/bin/env python3
"""Construit data/<sous-thème>.js (pages eN-paper1a.html et eN-paper2.html) à partir d'un export de l'index.

Usage :
    python3 -I scripts/import_index.py questions_E3_1.json     # data/e3.js, contenu de scripts/e3_content.py
    python3 -I scripts/import_index.py questions_E1.json       # data/e1.js, contenu de scripts/e1_content.py

Même principe que import_b4.py : l'export ne donne que la liste des questions (aperçus de l'index), sans
réponse ni markscheme. Ils sont repris de data/paper1a.js et data/paper2.js quand le texte de la question
de l'export y est retrouvé.

- QCM : réponse de data/paper1a.js ; méthode de scripts/<sous-thème>_content.py (METHODS) quand elle existe, avec la
  même réponse. Les QCM absents des données mais complets (EXTRA_QCM) ont une réponse calculée par W4ss Academy.
  Les QCM dont le numéro désigne une autre question dans data/paper1a.js et qui sont incomplets dans
  l'export (sans réponses proposées ou sans figure) sont écartés.
- Paper 2 : les parties sont retrouvées par leur texte dans toutes les questions du même sujet (les
  libellés de data/paper2.js sont souvent faux : « i » pour « b(i) »). Les questions de FULL sont données
  en entier ; les autres ne montrent que leurs parties E.3, avec un avertissement. Quand data/paper2.js
  mélange les markschemes de plusieurs parties, MS_BLOCKS indique le bon bloc. Une partie absente des
  données, mais complète dans l'export, prend sa solution dans EXTRA_P2 (rédigée par W4ss Academy).
- Les questions des annales (2024, 2025…) déjà ajoutées par import_annales.py sont gardées.
"""
import importlib
import json
import os
import re
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_data import compact  # noqa: E402
from build_exam import load_js  # noqa: E402
from build_subtopic import display, norm, sort_key  # noqa: E402
from import_annales import is_annales  # noqa: E402
from import_b4 import MISSING, STEM_NOTE, chunk, marks_of, pieces, strip_label, text  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NO_MS = '<p class="w4ss-note">The markscheme of this part is missing from the source.</p>'
W4SS_MS = ('<p class="w4ss-note">Worked solution by W4ss Academy: this part and its markscheme are missing from '
           'the data; the statement is the one shown in the Questionbank list.</p>')


C = None   # module de contenu du sous-thème (e3_content, e1_content…)


def blocks(ms):
    return re.findall(r'<div class="card-body">.*?</div>(?=<div class="card-body">|$)', ms or "", re.S)


def dedup(ms):
    """Markscheme répété deux fois à la suite dans la source : on n'en garde qu'un."""
    ms = compact(ms)
    for pat in (r'<div class="card-body">.*?</div>(?=<div class="card-body">|$)', r"<p[ >].*?</p>"):
        items = re.findall(pat, ms, re.S)
        half = len(items) // 2
        if half and len(items) % 2 == 0 and [re.sub(r"\s+", " ", x) for x in items[:half]] == \
                [re.sub(r"\s+", " ", x) for x in items[half:]]:
            cut = ms.index(items[half], ms.index(items[half - 1]) + len(items[half - 1]))
            return ms[:cut] + ms[ms.rindex(items[-1]) + len(items[-1]):]
    return ms


def fix(parent, key, h):
    for old, new in C.FIXES.get((parent, key), []):
        h, n = re.subn(old, new, h, flags=re.S)
        assert n, f"{parent} ({key}) : correction non appliquée"
    return h


def ol(steps):
    return "<ol>" + "".join(f"<li>{s}</li>" for s in steps) + "</ol>"


def main(path):
    global C
    export = json.load(open(path, encoding="utf-8"))
    code = export["source"]["section"].split()[0]
    title = export["source"]["section"][len(code) + 1:]
    slug = code.lower().replace(".", "")
    C = importlib.import_module(slug + "_content")
    missing_note = MISSING.replace("B.4", code)
    p1 = {q["id"]: q for q in load_js(os.path.join(ROOT, "data", "paper1a.js"))}
    p2 = load_js(os.path.join(ROOT, "data", "paper2.js"))
    by_id = {q["id"]: q for q in p2}

    # ---------- QCM ----------
    p1a, dropped = [], []
    for q in (x for x in export["questions"] if x["type"] == "qcm"):
        meta = dict(id=q["id"], key=q["id"], tag=C.SUBTOPICS[q["subtopic"]], session=q["session"],
                    level=q["source_level"], tz=q["time_zone"], num=q["question_number"], topics=[code[0]],
                    subtopics=[code])
        src = p1.get(q["id"])
        if src and chunk(q["question_html"]) in text(src["q"]):
            answer, q_html = src["answer"], compact(src["q"])
        elif q["id"] in C.EXTRA_QCM:
            answer, q_html = C.EXTRA_QCM[q["id"]]
        else:
            dropped.append(q["id"])
            continue
        method = ""
        if q["id"] in C.METHODS:
            m_answer, steps = C.METHODS[q["id"]]
            assert m_answer == answer, f"{q['id']} : réponse {answer} ≠ méthode {m_answer}"
            method = ol(steps)
        p1a.append(OrderedDict(meta, answer=answer, q=q_html, ms="", er="", method=method,
                               w4ss=q["id"] in C.EXTRA_QCM))
    unused = set(C.METHODS) - {q["id"] for q in p1a}
    assert not unused, f"méthodes sans QCM : {unused}"

    # ---------- Paper 2 : parties du sous-thème regroupées par question ----------
    groups = OrderedDict()
    for q in (x for x in export["questions"] if x["type"] != "qcm"):
        m = re.match(r"(\w+\.2\.\w+\.TZ\d)\.(\d+)(.*)$", q["id"])
        groups.setdefault(f"{m.group(1)}.{m.group(2)}", []).append((norm(m.group(3)), q))

    out, no_ms = [], []
    for parent, items in groups.items():
        session, _, level, tz, num = parent.split(".")
        hits = sorted({k for k, _ in items}, key=sort_key)
        own = pieces(by_id[parent]) if parent in by_id else OrderedDict()
        prefix = parent.rsplit(".", 1)[0]
        cands = list(own.items()) + [kv for e in p2 if e["id"].startswith(prefix + ".") and e["id"] != parent
                                     for kv in pieces(e).items()]

        if parent in C.FULL:
            found = {k: next((v for kk, v in own.items() if chunk(q["question_html"]) in text(v["q"])), None)
                     for k, q in items}
            assert all(found[k] is own.get(k) for k in found), f"{parent} : parties non retrouvées dans la question"
            parts = [OrderedDict(label=display(k), key=k, subtopics=[code] if k in hits else [], pre=v.get("pre", ""),
                                 q=fix(parent, k, strip_label(v["q"])), ms=dedup(v.get("ms")),
                                 er=compact(v.get("er")))
                     for k, v in own.items()]
            if parent in C.STEMS:
                parts[0]["pre"] = STEM_NOTE + C.STEMS[parent]["intro"]
            out.append(OrderedDict(id=parent, session=session, level=level, tz=tz, num=num, hits=hits,
                                   marks=sum(marks_of(p["q"]) for p in parts), parts=parts, aliases=[],
                                   complete=True))
            continue

        parts = []
        for k, q in sorted(items, key=lambda kv: sort_key(kv[0])):
            v = next((v for _, v in cands if chunk(q["question_html"]) in text(v["q"])), None)
            q_html = strip_label(v["q"]) if v else compact(q["question_html"])
            ms = dedup(v.get("ms")) if v else ""
            if (parent, k) in C.MS_BLOCKS:
                src_key, n = C.MS_BLOCKS[(parent, k)]
                ms = compact(blocks(own[src_key]["ms"])[n])
            elif v and len(blocks(v.get("ms"))) > 1:
                sys.exit(f"{parent} ({k}) : markscheme de plusieurs parties, à préciser dans MS_BLOCKS")
            if not v and (parent, k) in C.EXTRA_P2:
                ms = W4SS_MS + C.EXTRA_P2[(parent, k)]
            if not ms:
                no_ms.append(f"{parent}{k}")
                ms = NO_MS
            parts.append(OrderedDict(label=display(k), key=k, subtopics=[code], pre="", q=fix(parent, k, q_html),
                                     ms=ms, er=compact(v.get("er")) if v else ""))
        parts[0]["pre"] = missing_note
        out.append(OrderedDict(id=parent, session=session, level=level, tz=tz, num=num, hits=hits,
                               marks=sum(marks_of(p["q"]) for p in parts), parts=parts, aliases=[],
                               complete=False))

    target = os.path.join(ROOT, "data", slug + ".js")
    sub = OrderedDict(code=code, title=title, source=os.path.basename(path), p1a=p1a, p2=out)
    if os.path.exists(target):                     # questions des annales (import_annales.py) : gardées, en tête
        old = load_js(target)
        sub["p1a"] = [q for q in old["p1a"] if is_annales(q)] + p1a
        sub["p2"] = [q for q in old["p2"] if is_annales(q)] + out
        for key in ("source_2024", "sources_annales"):
            if key in old:
                sub[key] = old[key]
    with open(target, "w", encoding="utf-8") as f:
        f.write("window.QB_SUB = ")
        json.dump(sub, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
    print(f"{slug}.js : {len(p1a)} QCM ({sum(1 for q in p1a if q['method'])} avec méthode), {len(out)} questions "
          f"Paper 2 ({sum(len(q['hits']) for q in out)} parties {code})")
    print(f"  QCM écartés (incomplets dans l'export, autre question sous ce numéro dans les données) : {dropped}")
    print(f"  parties sans markscheme : {no_ms}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
