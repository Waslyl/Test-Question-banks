#!/usr/bin/env python3
"""Construit data/e3.js (pages e3-paper1a.html et e3-paper2.html) à partir de l'export E.3.

Usage :
    python3 -I scripts/import_e3.py questions_E3_1.json

Même principe que import_b4.py : l'export ne donne que la liste des questions (aperçus de l'index), sans
réponse ni markscheme. Ils sont repris de data/paper1a.js et data/paper2.js quand le texte de la question
de l'export y est retrouvé.

- QCM : réponse de data/paper1a.js ; méthode de scripts/e3_content.py (METHODS) quand elle existe, avec la
  même réponse. Deux QCM absents des données (EXTRA_QCM) ont une réponse calculée par W4ss Academy.
  Les QCM dont le numéro désigne une autre question dans data/paper1a.js et qui sont incomplets dans
  l'export (sans réponses proposées ou sans figure) sont écartés.
- Paper 2 : les parties sont retrouvées par leur texte dans toutes les questions du même sujet (les
  libellés de data/paper2.js sont souvent faux : « i » pour « b(i) »). Les questions de FULL sont données
  en entier ; les autres ne montrent que leurs parties E.3, avec un avertissement. Quand data/paper2.js
  mélange les markschemes de plusieurs parties, MS_BLOCKS indique le bon bloc.
"""
import json
import os
import re
import sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_data import compact  # noqa: E402
from build_exam import load_js  # noqa: E402
from build_subtopic import display, norm, sort_key  # noqa: E402
from e3_content import EXTRA_QCM, FIXES, FULL, METHODS, MS_BLOCKS, STEMS, SUBTOPICS  # noqa: E402
from import_b4 import MISSING, STEM_NOTE, chunk, marks_of, pieces, strip_label, text  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE, TITLE = "E.3", "Radioactive decay"
MISSING = MISSING.replace("B.4", CODE)
NO_MS = '<p class="w4ss-note">The markscheme of this part is missing from the source.</p>'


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
    for old, new in FIXES.get((parent, key), []):
        h, n = re.subn(old, new, h, flags=re.S)
        assert n, f"{parent} ({key}) : correction non appliquée"
    return h


def ol(steps):
    return "<ol>" + "".join(f"<li>{s}</li>" for s in steps) + "</ol>"


def main(path):
    export = json.load(open(path, encoding="utf-8"))
    p1 = {q["id"]: q for q in load_js(os.path.join(ROOT, "data", "paper1a.js"))}
    p2 = load_js(os.path.join(ROOT, "data", "paper2.js"))
    by_id = {q["id"]: q for q in p2}

    # ---------- QCM ----------
    p1a, dropped = [], []
    for q in (x for x in export["questions"] if x["type"] == "qcm"):
        meta = dict(id=q["id"], key=q["id"], tag=SUBTOPICS[q["subtopic"]], session=q["session"],
                    level=q["source_level"], tz=q["time_zone"], num=q["question_number"], topics=["E"],
                    subtopics=[CODE])
        src = p1.get(q["id"])
        if src and chunk(q["question_html"]) in text(src["q"]):
            answer, q_html = src["answer"], compact(src["q"])
        elif q["id"] in EXTRA_QCM:
            answer, q_html = EXTRA_QCM[q["id"]]
        else:
            dropped.append(q["id"])
            continue
        method = ""
        if q["id"] in METHODS:
            m_answer, steps = METHODS[q["id"]]
            assert m_answer == answer, f"{q['id']} : réponse {answer} ≠ méthode {m_answer}"
            method = ol(steps)
        p1a.append(OrderedDict(meta, answer=answer, q=q_html, ms="", er="", method=method,
                               w4ss=q["id"] in EXTRA_QCM))
    unused = set(METHODS) - {q["id"] for q in p1a}
    assert not unused, f"méthodes sans QCM : {unused}"

    # ---------- Paper 2 : parties E.3 regroupées par question ----------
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

        if parent in FULL:
            found = {k: next((v for kk, v in own.items() if chunk(q["question_html"]) in text(v["q"])), None)
                     for k, q in items}
            assert all(found[k] is own.get(k) for k in found), f"{parent} : parties non retrouvées dans la question"
            parts = [OrderedDict(label=display(k), key=k, subtopics=[CODE] if k in hits else [], pre=v.get("pre", ""),
                                 q=fix(parent, k, strip_label(v["q"])), ms=dedup(v.get("ms")),
                                 er=compact(v.get("er")))
                     for k, v in own.items()]
            if parent in STEMS:
                parts[0]["pre"] = STEM_NOTE + STEMS[parent]["intro"]
            out.append(OrderedDict(id=parent, session=session, level=level, tz=tz, num=num, hits=hits,
                                   marks=sum(marks_of(p["q"]) for p in parts), parts=parts, aliases=[],
                                   complete=True))
            continue

        parts = []
        for k, q in sorted(items, key=lambda kv: sort_key(kv[0])):
            v = next((v for _, v in cands if chunk(q["question_html"]) in text(v["q"])), None)
            q_html = strip_label(v["q"]) if v else compact(q["question_html"])
            ms = dedup(v.get("ms")) if v else ""
            if (parent, k) in MS_BLOCKS:
                src_key, n = MS_BLOCKS[(parent, k)]
                ms = compact(blocks(own[src_key]["ms"])[n])
            elif v and len(blocks(v.get("ms"))) > 1:
                sys.exit(f"{parent} ({k}) : markscheme de plusieurs parties, à préciser dans MS_BLOCKS")
            if not ms:
                no_ms.append(f"{parent}{k}")
                ms = NO_MS
            parts.append(OrderedDict(label=display(k), key=k, subtopics=[CODE], pre="", q=fix(parent, k, q_html),
                                     ms=ms, er=compact(v.get("er")) if v else ""))
        parts[0]["pre"] = MISSING
        out.append(OrderedDict(id=parent, session=session, level=level, tz=tz, num=num, hits=hits,
                               marks=sum(marks_of(p["q"]) for p in parts), parts=parts, aliases=[],
                               complete=False))

    target = os.path.join(ROOT, "data", "e3.js")
    with open(target, "w", encoding="utf-8") as f:
        f.write("window.QB_SUB = ")
        json.dump(OrderedDict(code=CODE, title=TITLE, source=os.path.basename(path), p1a=p1a, p2=out),
                  f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
    print(f"e3.js : {len(p1a)} QCM ({sum(1 for q in p1a if q['method'])} avec méthode), {len(out)} questions "
          f"Paper 2 ({sum(len(q['hits']) for q in out)} parties E.3)")
    print(f"  QCM écartés (incomplets dans l'export, autre question sous ce numéro dans les données) : {dropped}")
    print(f"  parties sans markscheme : {no_ms}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
