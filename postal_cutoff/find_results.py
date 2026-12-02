"""India Post 'Recruitment & Results' list se 2026 ke GDS->MTS / Postman result PDF dhoondhna.

Output: postal_cutoff/out/listing.json  (sab milte-julte rows: date, subject, id, circle)
Env: MAX_PAGES (default 15) - list ke kitne page palatne hain
"""
import json, os, re
from playwright.sync_api import sync_playwright

URL = "https://utilities.cept.gov.in/DOP/ViewUploads.aspx?uid=11"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
MAX_PAGES = int(os.environ.get("MAX_PAGES", "15"))

CIRCLES = {
    "UP": r"uttar\s*pradesh|\bu\.?\s?p\.?\s*circle|lucknow",
    "Bihar": r"bihar|patna",
    "MP": r"madhya\s*pradesh|\bm\.?\s?p\.?\s*circle|bhopal",
    "Rajasthan": r"rajasthan|jaipur",
    "Maharashtra": r"maharashtra|maharastra|mumbai",
}


def circle_of(text):
    for c, rx in CIRCLES.items():
        if re.search(rx, text, re.I):
            return c
    return ""


def wanted(subject):
    s = subject.lower()
    if "2026" not in s:
        return False
    if not re.search(r"gds|gramin|dak sevak", s):
        return False
    if not re.search(r"mts|multi.?tasking|postman|mail\s*guard", s):
        return False
    return bool(re.search(r"result|merit|marks|successful|selected", s))


def rows_on_page(page):
    rows = []
    for tr in page.query_selector_all("tr"):
        a = tr.query_selector("a[href*='pdfbind'], a[href*='id=']")
        txt = " ".join(tr.inner_text().split())
        if not a or len(txt) < 30:
            continue
        href = a.get_attribute("href") or ""
        m = re.search(r"id=(\d+)", href)
        if not m:
            continue
        d = re.search(r"\d{2}/\d{2}/\d{4}", txt)
        rows.append({"id": int(m.group(1)), "date": d.group(0) if d else "", "subject": txt})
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
            for r in rows_on_page(page):
                if r["id"] in seen:
                    continue
                seen.add(r["id"])
                if wanted(r["subject"]):
                    r["circle"] = circle_of(r["subject"])
                    found.append(r)
            print(f"page {n}: total seen {len(seen)}, matching {len(found)}", flush=True)
            nxt = page.query_selector(f"a[href*=\"Page${n + 1}\"]") or page.query_selector(f"xpath=//a[normalize-space(text())='{n + 1}']")
            if not nxt:
                dots = page.query_selector_all("xpath=//a[normalize-space(text())='...']")
                nxt = dots[-1] if dots and n % 10 == 0 else None
            if not nxt:
                print("aage page nahi mila, ruk gaye")
                break
            nxt.click()
            page.wait_for_load_state("networkidle", timeout=120000)
        b.close()
    json.dump(found, open(os.path.join(OUT, "listing.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for r in found:
        print(r["circle"] or "?", r["id"], r["date"], r["subject"][:150])


if __name__ == "__main__":
    main()
