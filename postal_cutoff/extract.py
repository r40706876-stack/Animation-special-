"""Result PDF -> har chune gaye GDS saathi ke ank (naam nahi) -> varg-wise sabse ooncha / aakhri chayan.

Input : postal_cutoff/out/listing.json (find_results.py se) + env EXTRA_IDS="123,456" (zaroorat ho to)
Output: postal_cutoff/out/docs/<id>.json   (PDF ki pehchaan + saari rows)
        postal_cutoff/out/summary.json + summary.md
        postal_cutoff/out/proof/<circle>_<post>_<cat>.png  (aakhri chayan wala page - video mein saboot)
Env   : GEMINI_API_KEYS / GEMINI_API_KEY, TARGET_CIRCLES (default UP,Bihar,MP,Rajasthan,Maharashtra)
"""
import base64, json, os, re, sys, time
import requests
import pypdfium2 as pdfium

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
PDFS = "/tmp/postal_pdfs"
KEYS = list(dict.fromkeys(k for k in re.split(r"[,\s]+", os.environ.get("GEMINI_API_KEYS", "") + "," + os.environ.get("GEMINI_API_KEY", "")) if k))
MODELS = [m for m in os.environ.get("GEMINI_MODELS", "gemini-3.5-flash,gemini-3-flash-preview,gemini-2.5-flash,gemini-2.5-pro").split(",") if m]
TARGETS = [c.strip() for c in os.environ.get("TARGET_CIRCLES", "UP,Bihar,MP,Rajasthan,Maharashtra").split(",") if c.strip()]
DEAD = set()
PDF_URL = "https://utilities.cept.gov.in/dop/pdfbind.ashx?id={}"


def call(parts):
    """Har key x model ek-ek baar; minute wali limit par agli key par jao (ruko mat). Sab ruke to 30s ruk kar dobara."""
    last = ""
    body = {"contents": [{"parts": parts}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
    for rnd in range(5):
        for k in KEYS:
            for m in MODELS:
                if (k, m) in DEAD:
                    continue
                try:
                    r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                                      params={"key": k}, timeout=300, json=body)
                except requests.RequestException as e:
                    last = f"{m}: network {e}"; continue
                if r.status_code == 200:
                    try:
                        out = r.json()["candidates"][0]["content"]["parts"]
                        return json.loads("".join(x.get("text", "") for x in out))
                    except Exception as e:
                        last = f"{m}: parse {e}"; continue
                last = f"{m}: HTTP {r.status_code} {r.text[:150]}"
                if r.status_code == 429 and "PerMinute" in r.text:
                    continue  # is minute ki limit - agli key/model
                if r.status_code in (429, 404, 403, 400):
                    DEAD.add((k, m))
        if all((k, m) in DEAD for k in KEYS for m in MODELS):
            raise RuntimeError("HTTP 429 sab keys/models ki aaj ki limit khatam. " + last)
        time.sleep(30)
    raise RuntimeError("Gemini fail: " + last)


def img_part(doc, i, dpi=115):
    path = f"/tmp/pg_{i}.png"
    doc[i].render(scale=dpi / 72).to_pil().save(path)
    return {"inline_data": {"mime_type": "image/png", "data": base64.b64encode(open(path, "rb").read()).decode()}}


CLASSIFY = """These are the first pages of an India Post (Department of Posts) PDF. Identify it. Return JSON:
{"circle": "postal circle name in English, e.g. Uttar Pradesh / Bihar / Madhya Pradesh / Rajasthan / Maharashtra",
 "exam_date": "date the written exam was held, dd.mm.yyyy",
 "vacancy_year": 2026,
 "posts": ["MTS" and/or "Postman" and/or "Mail Guard" - posts whose SELECTED-candidate lists are in this PDF],
 "candidates": "GDS" or "MTS" or "mixed",
 "doc": "selection_list" (list of selected/successful candidates) | "all_marks" (marks of all candidates, selection not marked) | "answer_key" | "other",
 "supplementary": true if this is a supplementary / additional / next-in-merit list, else false,
 "merit_basis": "which marks decide merit as written in the letter, e.g. Paper-I out of 100, or Paper I+II out of 150",
 "max_marks": number or null}"""

ROWS = """These are pages {pages} of an India Post result PDF ({circle}, posts {posts}). Read EVERY candidate row in EVERY table on these pages.
Do NOT write any names or roll numbers. For each row return:
{{"page": page number, "sno": serial number,
 "post": "MTS" / "Postman" / "Mail Guard" (from the table/annexure heading),
 "ctype": "GDS" or "MTS" (who the candidate is, from heading or designation column; BPM/ABPM/Dak Sevak/GDS = GDS),
 "own_cat": category printed for the candidate (UR/OBC/SC/ST/EWS),
 "sel_cat": the vacancy category the candidate is SELECTED AGAINST if such a column exists, else same as own_cat,
 "pwbd": true if the row is a PwBD/PH/VH/OH/HH candidate or selected 'against relaxation', else false,
 "marks": the marks number used for merit (the total/merit column as described: {basis}),
 "max": maximum of that marks column if printed else null,
 "pct": percentage column value if printed else null,
 "status": "selected" ONLY if this candidate was actually selected/recommended/allotted a real division or unit (if the table has a 'Unit Allotted' / 'Division allotted' column, it must name a real unit). "not_selected" if not selected, not qualified, absent, or remark like 'Non availability of vacancy' / no unit allotted. "unknown" if the row is blacked out / redacted or unreadable.}}
If a row's marks cell is blacked out or unreadable, set "marks": null and "status": "unknown".
Return {{"rows": [...]}}. Use exactly what is printed; if a cell is unreadable use null. Skip vacancy tables (they have no candidate)."""


def classify(doc):
    parts = [img_part(doc, i) for i in range(min(2, len(doc)))]
    parts.append({"text": CLASSIFY})
    return call(parts)


def read_rows(doc, info, batch=3):
    rows = []
    for s in range(0, len(doc), batch):
        pages = list(range(s, min(s + batch, len(doc))))
        parts = [img_part(doc, i) for i in pages]
        parts.append({"text": ROWS.format(pages=[p + 1 for p in pages], circle=info.get("circle"), posts=info.get("posts"), basis=info.get("merit_basis"))})
        try:
            got = call(parts).get("rows", [])
        except RuntimeError as e:
            print("  rows fail", pages, e, flush=True)
            if "429" in str(e):
                raise
            continue
        rows += got
        print(f"  pages {pages[0]+1}-{pages[-1]+1}: {len(got)} rows", flush=True)
    return rows


def num(v):
    try:
        return float(str(v).replace("%", "").strip())
    except Exception:
        return None


def summarize(docs):
    groups = {}
    for d in docs:
        info = d["info"]
        if info.get("doc") != "selection_list":
            continue
        for r in d["rows"]:
            if r.get("ctype") != "GDS" or r.get("status") == "not_selected":
                continue
            m = num(r.get("marks"))
            if m is None:
                continue
            if r.get("status") != "selected":
                continue
            cat = (r.get("sel_cat") or r.get("own_cat") or "?").upper().strip()
            if re.search(r"PH|PWD|OH|VH|HH", cat):
                r["pwbd"] = True
            cat = re.sub(r"[-\s(]*(PH|PWD|OH|VH|HH|\d).*$", "", cat).strip() or cat  # UR-01 -> UR
            key = (d["circle"], r.get("post") or "?", cat)
            g = groups.setdefault(key, {"circle": d["circle"], "post": key[1], "cat": cat, "n": 0, "max": None, "min": None,
                                        "min_pwbd_incl": None, "max_marks": num(r.get("max")) or num(info.get("max_marks")),
                                        "min_src": None, "max_src": None, "supplementary_min": None})
            src = {"id": d["id"], "page": r.get("page"), "sno": r.get("sno"), "supplementary": bool(info.get("supplementary"))}
            if info.get("supplementary"):
                if g["supplementary_min"] is None or m < g["supplementary_min"]:
                    g["supplementary_min"] = m
                continue
            g["n"] += 1
            if g["max"] is None or m > g["max"]:
                g["max"], g["max_src"] = m, src
            if g["min_pwbd_incl"] is None or m < g["min_pwbd_incl"]:
                g["min_pwbd_incl"] = m
            if not r.get("pwbd") and (g["min"] is None or m < g["min"]):
                g["min"], g["min_src"] = m, src
    return sorted(groups.values(), key=lambda g: (g["circle"], g["post"], g["cat"]))


def proof(summary, docs_by_id):
    os.makedirs(os.path.join(OUT, "proof"), exist_ok=True)
    for g in summary:
        s = g.get("min_src")
        if not s or not s.get("page"):
            continue
        try:
            doc = pdfium.PdfDocument(os.path.join(PDFS, f"{s['id']}.pdf"))
            p = int(s["page"]) - 1
            name = re.sub(r"\W+", "_", f"{g['circle']}_{g['post']}_{g['cat']}") + ".png"
            doc[p].render(scale=110 / 72).to_pil().save(os.path.join(OUT, "proof", name))
            g["proof"] = "proof/" + name
        except Exception as e:
            print("proof fail", g["circle"], g["cat"], e)


def main():
    if not KEYS:
        sys.exit("Gemini key nahi mili - kuch nahi chalaya")
    print("Gemini keys:", len(KEYS), flush=True)
    os.makedirs(os.path.join(OUT, "docs"), exist_ok=True)
    os.makedirs(PDFS, exist_ok=True)
    listing = json.load(open(os.path.join(OUT, "listing.json"), encoding="utf-8")) if os.path.exists(os.path.join(OUT, "listing.json")) else []
    extra = [int(x) for x in re.split(r"[,\s]+", os.environ.get("EXTRA_IDS", "")) if x.isdigit()]
    # EXTRA_IDS diye hain to SIRF wahi PDF padho (faltu Gemini kharch nahi)
    ids = extra if extra else [r["id"] for r in listing if r.get("circle") in TARGETS] + [r["id"] for r in listing if not r.get("circle")]
    ids = list(dict.fromkeys(ids))
    print("PDFs to check:", ids, flush=True)
    docs = []
    for i in ids:
        cache = os.path.join(OUT, "docs", f"{i}.json")
        path = os.path.join(PDFS, f"{i}.pdf")
        if not os.path.exists(path):
            r = requests.get(PDF_URL.format(i), timeout=180)
            open(path, "wb").write(r.content)
        if os.path.exists(cache):
            docs.append(json.load(open(cache, encoding="utf-8")))
            print(i, "cache se", flush=True)
            continue
        try:
            doc = pdfium.PdfDocument(path)
        except Exception as e:
            print(i, "PDF nahi khula", e); continue
        try:
            info = classify(doc)
        except RuntimeError as e:
            print(i, "classify fail", e)
            if "429" in str(e):
                break
            continue
        circle = next((c for c, rx in {"UP": "uttar", "Bihar": "bihar", "MP": "madhya", "Rajasthan": "rajasthan", "Maharashtra": "maharas"}.items()
                       if re.search(rx, str(info.get("circle", "")), re.I)), str(info.get("circle", "")))
        print(i, circle, info, flush=True)
        d = {"id": i, "url": PDF_URL.format(i), "circle": circle, "pages": len(doc), "info": info, "rows": []}
        # sirf asli chayan suchi padho (sab ke ank wali list mein chayan likha nahi hota - quota barbaad)
        if circle in TARGETS and info.get("doc") == "selection_list" and str(info.get("vacancy_year")) == "2026" and info.get("candidates") in ("GDS", "mixed"):
            try:
                d["rows"] = read_rows(doc, info)
            except RuntimeError as e:
                print("Gemini limit khatam, jitna bana save", e)
                json.dump(d, open(cache + ".partial", "w", encoding="utf-8"), ensure_ascii=False)
                break
        json.dump(d, open(cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        docs.append(d)
    summary = summarize(docs)
    proof(summary, {d["id"]: d for d in docs})
    json.dump(summary, open(os.path.join(OUT, "summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    lines = ["# GDS cutoff 2026 - chune gaye GDS saathiyon ke ank (aadhikarik PDF se)", "",
             "| Circle | Post | Varg | Chune gaye | Sabse ooncha | Aakhri chayan (PwBD chhodkar) | PwBD sahit | Supplementary min | Max ank | Saboot |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for g in summary:
        s = g.get("min_src") or {}
        lines.append(f"| {g['circle']} | {g['post']} | {g['cat']} | {g['n']} | {g['max']} | {g['min']} | {g['min_pwbd_incl']} | {g['supplementary_min']} | {g['max_marks']} | id {s.get('id')} p{s.get('page')} |")
    lines += ["", "## Jo PDF dekhe", ""] + [f"- {d['id']} {d['circle']} - {d['info'].get('doc')} - posts {d['info'].get('posts')} - year {d['info'].get('vacancy_year')} - supp {d['info'].get('supplementary')} - {len(d['rows'])} rows - {d['url']}" for d in docs]
    open(os.path.join(OUT, "summary.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
