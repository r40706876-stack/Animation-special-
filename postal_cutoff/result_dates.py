"""Har circle ka GDS -> MTS result kab aaya: 2025 (pichhla saal) aur 2026 (is saal).
Sirf India Post 'Recruitment & Results' list padhta hai - koi PDF nahi, koi Gemini nahi.

Output: postal_cutoff/out/result_dates.json + result_dates.md
Env: MAX_PAGES (default 45)
"""
import json, os, re
from playwright.sync_api import sync_playwright

URL = "https://utilities.cept.gov.in/DOP/ViewUploads.aspx?uid=11"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
MAX_PAGES = int(os.environ.get("MAX_PAGES", "45"))

CIRCLES = {
    "Andhra Pradesh": r"andhra|\bA\.?P\.? circle", "Assam": r"assam", "Bihar": r"bihar",
    "Chhattisgarh": r"chhattisgarh|chattisgarh", "Delhi": r"delhi", "Gujarat": r"gujarat",
    "Haryana": r"haryana", "Himachal Pradesh": r"himachal", "Jammu & Kashmir": r"j\s*&\s*k|jammu",
    "Jharkhand": r"jharkhand", "Karnataka": r"karnataka", "Kerala": r"kerala",
    "Madhya Pradesh": r"madhya|\bM\.?\s?P\.?\s*circle", "Maharashtra": r"maharashtra|maharastra",
    "North East": r"north\s*east", "Odisha": r"odisha|orissa", "Punjab": r"punjab",
    "Rajasthan": r"rajasthan", "Tamil Nadu": r"tamil\s*nadu|tamilnadu", "Telangana": r"telangana",
    "Uttar Pradesh": r"uttar\s*pradesh|\bU\.?\s?P\.?\s*circle", "Uttarakhand": r"uttarakhand",
    "West Bengal": r"west\s*bengal|bengal",
}


def circle_of(text):
    for c, rx in CIRCLES.items():
        if re.search(rx, text, re.I):
            return c
    return ""


def kind(subject):
    """GDS -> MTS ka pehla (main) result? -> (vacancy_year, is_supplementary) ya None"""
    s = subject.lower()
    if not re.search(r"gds|gramin|dak sevak", s):
        return None
    if not re.search(r"\bmts\b|multi.?tasking", s):
        return None
    if re.search(r"postman|mail\s*guard", s) and not re.search(r"(cadre|post)s?\s+(of\s+)?(the\s+)?(mts|multi)|cadre\s+mts|for the cadre of mts", s):
        return None  # Postman ka result
    if re.search(r"pa\s*/\s*sa|postal assistant|sorting assistant", s):
        return None
    if not re.search(r"result|merit|successful|selected", s):
        return None
    # "postman ... from eligible MTS" (MTS se promotion) wale hatao
    if re.search(r"from eligible mts|mts official|mts candidates of limited", s):
        return None
    y = re.search(r"vacancy\s*year\s*(20\d\d)|for the (?:vacancy )?year\s*(20\d\d)|held on \d\d[./-]\d\d[./-](20\d\d)", s)
    year = int(next(g for g in y.groups() if g)) if y else None
    if year is None:  # order number se: ".../2025/..."
        m = re.search(r"/\s*(202[4-7])\b", s)
        year = int(m.group(1)) if m else None
    supp = bool(re.search(r"supplementary|corrigendum|revised|special drive|surplus", s))
    return year, supp


JS = """() => [...document.querySelectorAll('tr')].filter(tr => !tr.querySelector('tr')).map(tr => {
  const a = tr.querySelector("a[href*='pdfbind'], a[href*='id=']");
  return a ? {href: a.getAttribute('href') || '', txt: tr.innerText.replace(/\\s+/g, ' ').trim()} : null;
}).filter(Boolean)"""


def rows_on_page(page):
    rows = []
    for x in page.evaluate(JS):
        m = re.search(r"id=(\d+)", x["href"])
        if not m or len(x["txt"]) < 30:
            continue
        d = re.search(r"\d{2}/\d{2}/\d{4}", x["txt"])
        rows.append({"id": int(m.group(1)), "date": d.group(0) if d else "", "subject": x["txt"]})
    return rows


def main():
    os.makedirs(OUT, exist_ok=True)
    found, seen = [], set()
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:
            b = p.chromium.launch(channel="chrome")
        page = b.new_page()
        page.goto(URL, timeout=120000, wait_until="networkidle")
        for n in range(1, MAX_PAGES + 1):
            oldest = ""
            for r in rows_on_page(page):
                oldest = r["date"] or oldest
                if r["id"] in seen:
                    continue
                seen.add(r["id"])
                k = kind(r["subject"])
                if k:
                    r["year"], r["supplementary"] = k
                    r["circle"] = circle_of(r["subject"])
                    found.append(r)
            print(f"page {n}: seen {len(seen)}, MTS results {len(found)}, oldest {oldest}", flush=True)
            if oldest.endswith("2025") and oldest[3:5] in ("01", "02", "03", "04", "05", "06", "07", "08"):
                print("2025 ke exam se pehle tak pahunch gaye, ruk gaye")
                break
            nxt = page.query_selector(f"a[href*=\"Page${n + 1}\"]") or page.query_selector(f"xpath=//a[normalize-space(text())='{n + 1}']")
            if not nxt:
                dots = page.query_selector_all("xpath=//a[normalize-space(text())='...']")
                nxt = dots[-1] if dots and n % 10 == 0 else None
            if not nxt:
                print("aage page nahi mila, ruk gaye")
                break
            first = rows_on_page(page)[0]["id"] if rows_on_page(page) else None
            try:
                with page.expect_navigation(timeout=120000):
                    nxt.click()
            except Exception:
                page.wait_for_timeout(5000)
            page.wait_for_load_state("networkidle", timeout=120000)
            for _ in range(20):
                now = rows_on_page(page)
                if now and now[0]["id"] != first:
                    break
                page.wait_for_timeout(1000)
        b.close()

    def dmy(s):
        d, m, y = s.split("/")
        return (int(y), int(m), int(d))

    table = {}
    for r in found:
        if not r["circle"] or r["year"] not in (2025, 2026) or not r["date"]:
            continue
        slot = table.setdefault(r["circle"], {})
        key = f"{r['year']}{'_supp' if r['supplementary'] else ''}"
        if key not in slot or dmy(r["date"]) < dmy(slot[key]["date"]):  # sabse pehla elaan
            slot[key] = {"date": r["date"], "id": r["id"]}
    json.dump({"rows": found, "table": table}, open(os.path.join(OUT, "result_dates.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    lines = ["| Circle | 2025 result (pehla) | 2026 result (pehla) |", "|---|---|---|"]
    for c in sorted(table):
        t = table[c]
        a = t.get("2025") or t.get("2025_supp")
        b = t.get("2026") or t.get("2026_supp")
        lines.append(f"| {c} | {a['date'] + ' (id ' + str(a['id']) + ')' if a else '-'} | "
                     f"{b['date'] + ' (id ' + str(b['id']) + ')' if b else 'abhi nahi'} |")
    open(os.path.join(OUT, "result_dates.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
