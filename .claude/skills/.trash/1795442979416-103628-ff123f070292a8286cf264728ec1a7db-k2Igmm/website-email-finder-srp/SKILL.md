---
name: "website-email-finder-srp"
description: "Find contact emails (named roles, job titles or generic addresses, single or multiple per company) from each company's own website only, for a CSV/sheet of websites, in resumable batches."
---

# Website Email Finder (SRP)

Finds emails for a list of organisations (companies, clubs, associations, any sector, any language) **strictly from each organisation's own website**, with source evidence and a confidence score, written back in resumable batches.

## 0. Non-negotiable rules
1. **Website only.** Use only the URL in the input's website column (and where it redirects, if it is still the same organisation). Never use Google, LinkedIn, directories, federations, social media, WHOIS, or any other source.
2. **No guessing.** Never construct or pattern-guess an email (e.g. firstname@domain). Only emails visibly published on the site (incl. mailto links and obfuscated forms).
3. An email is tagged to a person/role **only if the page explicitly ties it** (e.g. "Président : x@…", a team card with name + title + email, or a mailbox literally named after the role such as secretariat@, sales@, hr@). A role word merely nearby on the page is NOT enough.
4. Exclude emails that are not the organisation's: web agency / host / CMS emails, dummy/template emails, emails on a domain that has been taken over (parked, betting/affiliate, unrelated business) or redirects to another company.
5. If nothing qualifies: Email = `Email not found` (still fill description, source URL, confidence).
6. Publicly listed business contacts only; don't collect anything behind logins/captchas. Remind the user once that personal emails of named individuals may fall under GDPR/local privacy law for outreach use.

## 1. Collect run settings first
If the user hasn't given them, ask (AskUserQuestion) for anything missing; use defaults otherwise and state them.

| Setting | Options | Default |
|---|---|---|
| Input file + website column | path / sheet, column name | ask |
| Rows to skip | e.g. exclude websites present in another file; rows already done | rows with `Confidence %` filled |
| **Mode** | `single` = one best email per input row; `multiple` = every qualifying person/email | single |
| **Targets (priority order)** | Positions (President, Secretary, Treasurer, CEO/MD, Founder…), free-text job titles ("Head of Procurement", "Marketing Manager"), and/or `generic` (contact@/info@/office@) | ask |
| Fallback | If no target found: fall back to generic? / any other official? / nothing | generic |
| Languages | any; role synonyms are auto-expanded across EN FR ES DE IT PT NL — add others on request | auto |
| Batch size | rows per batch | 50 |
| Batches per chat | stop and ask user to open a new chat | 10 |
| Output | `same` file (single mode only) or `new` file | single→same, multiple→new `<input>_emails.csv` |
| Pilot | run first N rows and stop for review | 50 on first run |

Then confirm understanding in ≤5 bullets before crawling.

### Expanding targets into synonyms
For every target build a regex of multilingual synonyms (start from the `ROLES` dict in the script and extend it). Examples:
- President → président(e), co-président, presidente, präsident(in), chairman/chairperson, voorzitter, vorsitzende
- Secretary → secrétaire (générale), secrétariat, secretary, secretario/a, schriftführer, sekretariat, segreteria
- CEO/MD → CEO, managing director, directeur général, geschäftsführer, gérant, founder/fondateur, amministratore delegato
- Free-text titles (e.g. "Head of Procurement") → the title + translations + close variants (procurement/purchasing/achats/einkauf/compras manager/director/head/responsable). Pass extra page keywords via `--extra-kw` (e.g. `team,leadership,management`).
- Vice-/deputy-/adjoint roles are NOT the main role unless the user asks.

## 2. Output columns
Add missing columns at the end; never change other columns or rows.

| Column | Content |
|---|---|
| Email | chosen email or `Email not found` |
| Contact Name | person the email belongs to, if stated. If the email is non-personal but the site names an official matching a target, put that name and say so in the description |
| Contact Role | title exactly as written on the site (e.g. Présidente, Secrétaire générale, Head of Sales). Blank if nobody named |
| Email Type | matched target name (e.g. President, Secretary, Head of Procurement), `Generic`, `Other official`, or `Not found` |
| Email Source Description | short evidence, e.g. "Listed under PRÉSIDENT on Comité Directeur page", "Footer of every page", "Contact form only", "Domain parked", "obfuscated on page"; mention notable alternatives (e.g. secretariat email also present) |
| Email Source URL | exact page where the email/evidence appears |
| Confidence % | e.g. `85%` = confidence the info is correct AND that no higher-priority target email exists on the site |

**Single mode:** one result per input row (highest-priority target found, else fallback).
**Multiple mode (one row per person):** write to the output file one row per qualifying person/email, copying the input row's original columns, plus `Source Row #` (0-based index in input) and `Contact #` (1,2,3… ordered by target priority). A row with nothing found still gets one line (`Email not found`). Deduplicate identical email+person; a shared mailbox linked to several people → one line, names joined with "; ".

### Confidence guide
- Dead / parked / expired / DNS failure / placeholder site → 90–95% (Not found)
- Email explicitly labelled with the target role/person on a bureau/team/contact page → 90%+
- Generic email on contact page, and team/bureau/legal pages were checked → 80–90%
- Role-less email only in footer, or few pages loaded → 70–80%
- Only in page source, odd ownership, or label/link mismatch → 50–65%
- Site blocked (403/captcha/timeouts) → ≤30% + "needs manual review"

## 3. Environment setup (once per machine)
Prefer running on the user's computer shell when their folder is connected (`device_bash`); otherwise the cloud shell (needs open internet egress).
```bash
pip3 install --user playwright requests beautifulsoup4
python3 -m playwright install chromium
```
If Chromium fails with `error while loading shared libraries: libX…so` (no root): `ldd <chrome-headless-shell> | grep 'not found'`, then for each lib `apt-get download <pkg>` (e.g. libxdamage1), `dpkg -x <pkg>.deb ~/debs/ex`, and `export LD_LIBRARY_PATH=~/debs/ex/usr/lib/<arch>-linux-gnu` on every run. Background processes don't survive between shell calls — run each chunk in the foreground (≤ ~25 sites per call).

Write the script below to a scratch dir outside the user's folder (e.g. `~/email_finder/email_crawl.py`).

## 4. Batch workflow
1. Load input with Python `csv` (or the sheet). Determine eligible rows: not skipped, not already done (single: `Confidence %` filled; multiple: `Source Row #` already present in output). Keep a `progress_log.csv` next to the output: batch_no, first_row, last_row, rows_done, counts per Email Type, timestamp.
2. Take the next `batch size` eligible rows; write their websites to `sites.txt` (chunks of 10–25).
3. Crawl: `python3 email_crawl.py sites.txt out.json --max-pages 10 --concurrency 6 [--extra-kw ...]`.
4. Classify per site:
   - `note` UNREACHABLE / DEAD/PARKED / HTTP 4xx-5xx → Not found with that reason. REDIRECTED to another organisation → Not found (or evaluate if same org).
   - For each email occurrence use `pre`/`post` context + `roles_near` (hint only) + page URL to decide which person/role it belongs to, applying Rule 3. `href_mismatch` = visible text differs from link target → report the visible one, mention the mismatch, lower confidence.
   - Pick per mode/targets/priority/fallback. Names/roles of officials listed without emails can fill Contact Name/Role (say so in description).
   - Auto-decide clear cases. Only for ambiguous ones (several emails, unclear labels, odd ownership, nothing found on a live site) open the specific pages and print ~300 chars around keywords — keep tool output small to save tokens.
5. Write the batch **immediately** to the output (read-modify-write with Python csv; preserve encoding, line endings, column order; make a one-time `_BACKUP` copy before the first write if none exists). Never retype file contents by hand.
6. Append to `progress_log.csv`; post a 2-line summary (rows done, counts by Email Type, rows needing manual review).
7. Continue to the next batch. After the pilot or after `batches per chat`, stop and tell the user to start a new chat and invoke this skill again with the same settings — it resumes automatically.

## 5. Crawler script (`email_crawl.py`)
Renders pages in headless Chromium (handles JS sites), retries http, detects dead/parked sites, prioritises contact/legal/team/board pages in many languages, extracts plain, mailto, Cloudflare-protected and "[at]/[dot]" obfuscated emails with surrounding context. Extend `ROLES`, `HI`, `DEAD`, `JUNK` as needed.

```python
#!/usr/bin/env python3
"""Website-only email crawler.
  python3 email_crawl.py sites.txt out.json [--max-pages 10] [--concurrency 6] [--extra-kw "kw1,kw2"]
Output: list of {site,status,final,note,pages,emails[],src_only[]}; each email: email, kind, page, pre, post, roles_near, href_mismatch"""
import re, json, asyncio, argparse
from urllib.parse import urljoin, urlparse, unquote
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

SEP = "⁣"
EM = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,12}")
OBF = re.compile(r"([A-Za-z0-9._%+\-]+)\s*(?:\[\s*(?:at|arobase|@)\s*\]|\(\s*(?:at|arobase|@)\s*\)|\{\s*(?:at|@)\s*\})\s*([A-Za-z0-9\-]+(?:\s*(?:\.|\[\s*(?:dot|point|punkt|punto)\s*\]|\(\s*(?:dot|point|punkt|punto)\s*\)|\s+(?:dot|point|punkt|punto)\s+)\s*[A-Za-z0-9\-]+)+)", re.I)
OBF2 = re.compile(r"([A-Za-z0-9._%+\-]+)\s+(?:at|arobase|chez)\s+([A-Za-z0-9\-]+(?:\s+(?:dot|point|punkt|punto)\s+[A-Za-z0-9\-]+)+)", re.I)
DOTS = re.compile(r"\s*(?:\[\s*(?:dot|point|punkt|punto)\s*\]|\(\s*(?:dot|point|punkt|punto)\s*\)|\s+(?:dot|point|punkt|punto)\s+|\.)\s*", re.I)
JUNK = ("sentry", "wixpress", "example.", "domain.com", "@email.", "votre", "your", "nom@", "name@", "xxx", "exemple", "prenom", "@2x", "godaddy", "test@", "user@", "mail@mail")
BAD_EXT = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".css", ".js", ".pdf", ".zip", ".doc", ".docx", ".mp4")
HI = ["contact", "kontakt", "contatt", "contacto", "contato", "impressum", "mentions", "legal", "aviso-legal", "note-legali", "about", "a-propos", "apropos",
      "qui-sommes", "uber-uns", "ueber-uns", "chi-siamo", "quienes-somos", "sobre", "over-ons", "team", "equipe-dir", "equipo", "staff", "people", "leadership",
      "management", "direction", "directie", "bureau", "comite", "comité", "board", "organigram", "vorstand", "dirigeant", "governance", "gouvernance", "conseil",
      "consiglio", "junta", "directiva", "who-we-are", "president", "secretar", "nous-joindre"]
MID = ["club", "association", "verein", "company", "entreprise", "unternehmen", "azienda", "empresa", "equipe"]
LOW = re.compile(r"actualit|news|blog|article|press|photo|video|galer|album|saison-20|/20\d\d/|shop|boutique|store|product|produit|cart|panier|categor|tag/|calendar|calendrier|match|result|event|career|job|emploi", re.I)
DEAD = re.compile(r"buy this domain|domain (?:is )?for sale|domaine est à vendre|domain is expired|domaine (?:a )?expiré|parkingcrew|sedo|hugedomains|dan\.com|may be for sale|seo\.domains|under construction|en construction|en maintenance|maintenance mode|coming soon|account suspended|compte suspendu|default web page|welcome to nginx|it works!|site en cours d'installation|website pending setup|successfully registered for the highest bidder|désormais fermé", re.I)
ROLES = {
 "President": r"co-?pr[ée]sident(?:e)?s?|pr[ée]sident(?:e)?|presidente|pr[äa]sident(?:in)?|chair(?:man|woman|person)?|voorzitter|vorsitzende[rn]?",
 "Vice-President": r"vice[- ]?pr[ée]sident(?:e)?|vicepresidente|vize-?pr[äa]sident",
 "Secretary": r"secr[ée]tai?re(?: g[ée]n[ée]ral(?:e)?)?|secr[ée]tariat|secretar(?:y|io|ia|iat)|schriftf[üu]hrer(?:in)?|sekretariat|segreteria|segretari[oa]",
 "Treasurer": r"tr[ée]sori(?:er|[èe]re)|treasurer|tesorer[oa]|tesoriere|kassierer(?:in)?|schatzmeister",
 "CEO/MD": r"\bceo\b|chief executive|managing director|directeur g[ée]n[ée]ral|directrice g[ée]n[ée]rale|director general|gesch[äa]ftsf[üu]hrer(?:in)?|amministratore delegato|g[ée]rant(?:e)?|owner|propri[ée]taire|founder|fondateur|fondatrice|fundador",
 "Sales": r"sales|commercial|ventes?|vertrieb|vendite|ventas|business development",
 "Marketing": r"marketing|communication|kommunikation|comunicaci[oó]n|comunicazione",
 "HR": r"\bhr\b|human resources|ressources humaines|recursos humanos|personal(?:abteilung)?|risorse umane",
 "Procurement": r"procurement|purchasing|achats?|einkauf|compras|acquisti",
 "Finance": r"\bcfo\b|finance|comptab|accounting|buchhaltung|contabilidad|contabilit",
 "Webmaster": r"webmaster",
 "Generic": r"contact|info|kontakt|contatt|contacto|renseignements|nous [ée]crire|e-?mail\s*:|courriel",
}
ROLE_RX = {k: re.compile(v, re.I) for k, v in ROLES.items()}
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128 Safari/537.36"

def cfdecode(s):
    try:
        k = int(s[:2], 16); return "".join(chr(int(s[i:i+2], 16) ^ k) for i in range(2, len(s), 2))
    except Exception: return None

def roles_in(txt):
    out = []
    for k, rx in ROLE_RX.items():
        for m in rx.finditer(txt): out.append((m.end(), k, m.group(0)))
    out.sort(); return [f"{k}:{g}" for _, k, g in out]

def extract(url, html):
    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style", "noscript", "template"]): t.decompose()
    for el in soup.select("[data-cfemail]"):
        d = cfdecode(el.get("data-cfemail", ""))
        if d: el.replace_with(f" {d} {SEP}CF{SEP} ")
    for a in soup.select('a[href*="/cdn-cgi/l/email-protection#"]'):
        d = cfdecode(a["href"].split("#")[-1])
        if d: a.replace_with(f" {d} {SEP}CF{SEP} ")
    for a in soup.select('a[href^="mailto:" i]'):
        m = unquote(a["href"][7:].split("?")[0]).strip(); lbl = a.get_text(" ", strip=True)
        if EM.fullmatch(m):
            lm = EM.search(lbl or "")
            mis = f" {SEP}MISMATCH:{lbl}{SEP} " if lm and lm.group(0).lower() != m.lower() else ""
            a.replace_with(f" {lbl if not lm else ''} <{m}>{mis} ")
    text = re.sub(r"[ \t]+", " ", soup.get_text("\n", strip=True))
    found = []
    for m in EM.finditer(text):
        tail = text[m.end():m.end()+60]
        kind = "obfuscated-cloudflare" if SEP + "CF" in tail[:6] else ("mailto" if text[m.start()-1:m.start()] == "<" else "plain")
        mis = re.match(r">\s*" + SEP + "MISMATCH:([^" + SEP + "]*)", tail)
        found.append((m.group(0), m.start(), m.end(), kind, mis.group(1) if mis else ""))
    for m in list(OBF.finditer(text)) + list(OBF2.finditer(text)):
        e = f"{m.group(1)}@{DOTS.sub('.', m.group(2))}"
        if EM.fullmatch(e): found.append((e, m.start(), m.end(), "obfuscated-text", ""))
    clean = lambda x: x.replace(SEP + "CF" + SEP, "").replace("\n", " | ")
    out = []
    for e, s, en, kind, mis in found:
        el = e.strip(".").lower()
        if any(j in el for j in JUNK) or el.endswith(BAD_EXT): continue
        pre = text[max(0, s-200):s]
        prev = list(EM.finditer(pre)); pre_local = pre[prev[-1].end():] if prev else pre
        out.append({"email": el, "kind": kind, "page": url, "pre": clean(pre_local)[-160:], "post": clean(text[en:en+80]),
                    "roles_near": roles_in(pre_local[-120:]), "href_mismatch": mis})
    return out, BeautifulSoup(html, "html.parser")

def score(base, a, host, extra):
    h = a.get("href", "").strip()
    if not h or h.startswith(("mailto", "tel", "javascript", "#")): return None
    u = urljoin(base, h).split("#")[0]; p = urlparse(u)
    if p.netloc.replace("www.", "") != host or u.lower().endswith(BAD_EXT) or u.rstrip("/") == base.rstrip("/"): return None
    s = (unquote(p.path) + " " + a.get_text(" ", strip=True)).lower()
    sc = sum(5 for k in HI + extra if k in s) + (1 if any(k in s for k in MID) else 0) - (6 if LOW.search(p.path) else 0)
    return (sc, u) if sc > 0 else None

async def get(ctx, u):
    pg = await ctx.new_page()
    try:
        r = await pg.goto(u, timeout=25000, wait_until="domcontentloaded")
        try: await pg.wait_for_load_state("networkidle", timeout=5000)
        except Exception: pass
        await pg.wait_for_timeout(600)
        body = await pg.query_selector("body")
        return (r.status if r else None), pg.url, await pg.content(), (await pg.inner_text("body") if body else "")
    except Exception as e: return None, u, "", str(e)[:160]
    finally: await pg.close()

async def crawl(br, site, sem, a):
    async with sem:
        ctx = await br.new_context(ignore_https_errors=True, user_agent=UA)
        r = {"site": site, "status": None, "final": site, "note": "", "pages": [], "emails": [], "src_only": []}
        try:
            u0 = site if site.startswith("http") else "https://" + site
            st, fu, h, t = await get(ctx, u0)
            if not h and u0.startswith("https://"): st, fu, h, t = await get(ctx, "http://" + u0[8:])
            r["status"], r["final"] = st, fu
            if not h: r["note"] = "UNREACHABLE: " + t.split("\n")[0]; return r
            if st and st >= 400: r["note"] = f"HTTP {st}"
            if DEAD.search(t[:6000]) or len(t.strip()) < 40:
                r["note"] = (r["note"] + " | " if r["note"] else "") + "DEAD/PARKED: " + t[:140].replace("\n", " "); r["pages"].append(fu); return r
            host = urlparse(fu).netloc.replace("www.", "")
            e, soup = extract(fu, h); r["emails"] += e; r["pages"].append(fu)
            cand = sorted({x for x in (score(fu, l, host, a.extra) for l in soup.find_all("a", href=True)) if x}, key=lambda x: -x[0])
            links = list(dict.fromkeys(u for _, u in cand))[:a.max_pages]
            for s2, f2, h2, t2 in await asyncio.gather(*[get(ctx, u) for u in links]):
                if h2 and (not s2 or s2 < 400):
                    e2, _ = extract(f2, h2); r["pages"].append(f2); r["emails"] += e2
            known = {x["email"] for x in r["emails"]}
            for m in set(EM.findall(h)):
                m = m.lower().strip(".")
                if m not in known and not any(j in m for j in JUNK) and not m.endswith(BAD_EXT): r["src_only"].append(m)
            seen = set(); r["emails"] = [x for x in r["emails"] if not ((k := (x["email"], x["page"], x["pre"][-50:])) in seen or seen.add(k))]
            if urlparse(fu).netloc.replace("www.", "") != urlparse(u0).netloc.replace("www.", ""): r["note"] += f" | REDIRECTED to {fu}"
            return r
        finally: await ctx.close()

async def main(a):
    sites = [l.strip() for l in open(a.sites) if l.strip()]
    async with async_playwright() as p:
        br = await p.chromium.launch(); sem = asyncio.Semaphore(a.concurrency)
        res = await asyncio.gather(*[crawl(br, s, sem, a) for s in sites]); await br.close()
    json.dump(res, open(a.out, "w"), ensure_ascii=False, indent=1); print("done", len(res))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("sites"); ap.add_argument("out")
    ap.add_argument("--max-pages", type=int, default=10); ap.add_argument("--concurrency", type=int, default=6)
    ap.add_argument("--extra-kw", default=""); a = ap.parse_args(); a.extra = [k.strip().lower() for k in a.extra_kw.split(",") if k.strip()]
    asyncio.run(main(a))
```

### Quick review helper (print short context only)
```python
# python3 - <<'EOF'  (prints compact per-site summary from out.json)
import json
for r in json.load(open('out.json')):
    print('#', r['site'], r['status'], len(r['pages']), r['note'][:90])
    for e in r['emails'][:12]:
        print('  ', e['email'], e['kind'], e['roles_near'][-2:], ('MISMATCH:' + e['href_mismatch']) if e['href_mismatch'] else '', '|', e['pre'][-90:], '|', e['page'])
    if r['src_only']: print('   src_only:', r['src_only'][:4])
```

## 6. Final report to the user
After each chat: rows processed, counts by Email Type, list of rows needing manual review (blocked sites, low confidence), where the file was written, and how to resume.