#!/usr/bin/env python3
"""Build Vancouver-style references from Crossref (DOIs) and the arXiv API (arXiv IDs). Network use: DOIs/IDs only.
Usage: python3 scripts/format_refs.py ids.txt > out.md   (one identifier per line: doi:... or arXiv:...)"""
import json, sys, time, urllib.request, re, xml.etree.ElementTree as ET
UA = {"User-Agent": "research-ref-formatter/1.0"}
def get(u):
    for i in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()
        except Exception as e:
            err = e; time.sleep(2 * (i + 1))
    raise err
def auth(lst):
    names = [f"{a.get('family','')} {''.join(x[0] for x in re.split(r'[ .-]+', a.get('given','')) if x)}".strip() for a in lst]
    names = [n for n in names if n]
    return (", ".join(names[:3]) + (", et al." if len(names) > 3 else ".")) if names else ""
def doi(d):
    m = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(d)))["message"]
    title = (m.get("title") or [""])[0].rstrip(".")
    j = (m.get("short-container-title") or m.get("container-title") or [""])[0]
    if not j and m.get("institution"): j = m["institution"][0].get("name", "")
    y = None
    for k in ("published-print", "published-online", "issued", "posted", "created"):
        if m.get(k, {}).get("date-parts"): y = m[k]["date-parts"][0][0]; break
    vol = m.get("volume", ""); iss = m.get("issue", ""); pg = m.get("page", "") or m.get("article-number", "")
    tail = f"{y}" + (f";{vol}" if vol else "") + (f"({iss})" if iss else "") + (f":{pg}" if pg else "")
    typ = m.get("type", "")
    pre = " [preprint]" if typ == "posted-content" else ""
    return f"{auth(m.get('author', []))} {title}. {j}{pre}. {tail}. doi:{d}"
def arxiv(a):
    x = ET.fromstring(get(f"http://export.arxiv.org/api/query?id_list={a}"))
    ns = {"a": "http://www.w3.org/2005/Atom"}; e = x.find("a:entry", ns)
    t = " ".join(e.find("a:title", ns).text.split()).rstrip(".")
    names = [n.find("a:name", ns).text for n in e.findall("a:author", ns)]
    def ab(n):
        p = n.split(); return f"{p[-1]} {''.join(q[0] for q in p[:-1])}"
    au = ", ".join(ab(n) for n in names[:3]) + (", et al." if len(names) > 3 else ".")
    y = e.find("a:published", ns).text[:4]
    return f"{au} {t}. arXiv [preprint]. {y}. arXiv:{a}"
import urllib.parse
for line in open(sys.argv[1]):
    line = line.strip()
    if not line: continue
    try:
        print(doi(line[4:]) if line.lower().startswith("doi:") else arxiv(line[6:]))
    except Exception as ex:
        print(f"UNRESOLVED {line}: {ex}")
    time.sleep(0.3)
