"""Public scholarly metadata retrieval from OpenAlex, Crossref, and arXiv."""
import os, re, xml.etree.ElementTree as ET
import requests
from .models import Source

TIMEOUT = 20
HEADERS = {"User-Agent": "InfinityPaperOrchestra/0.1 (research metadata client)"}

def _year(value):
    try: return int(value) if value else None
    except (TypeError, ValueError): return None

def search_openalex(query: str, limit: int = 10) -> list[Source]:
    r = requests.get("https://api.openalex.org/works", params={"search": query, "per-page": limit}, headers=HEADERS, timeout=TIMEOUT)
    r.raise_for_status()
    out=[]
    for w in r.json().get("results", []):
        authors=[a.get("author",{}).get("display_name","") for a in w.get("authorships",[])]
        doi=(w.get("doi") or "").replace("https://doi.org/","") or None
        out.append(Source(w.get("title") or "Untitled", authors, _year(w.get("publication_year")), doi,
            w.get("doi") or w.get("id"), "", (w.get("primary_location") or {}).get("source",{}).get("display_name",""), "OpenAlex"))
    return out

def search_crossref(query: str, limit: int = 10) -> list[Source]:
    r=requests.get("https://api.crossref.org/works",params={"query":query,"rows":limit},headers=HEADERS,timeout=TIMEOUT)
    r.raise_for_status(); out=[]
    for w in r.json().get("message",{}).get("items",[]):
        authors=[(" ".join(filter(None,[a.get("given"),a.get("family")]))).strip() for a in w.get("author",[])]
        title=(w.get("title") or ["Untitled"])[0]
        date=(w.get("published-print") or w.get("published-online") or {}).get("date-parts",[[None]])[0]
        out.append(Source(title,authors,_year(date[0] if date else None),w.get("DOI"),w.get("URL"),
            (w.get("abstract") or "").replace("<jats:p>","").replace("</jats:p>",""),(w.get("container-title") or [""])[0],"Crossref"))
    return out

def search_arxiv(query: str, limit: int = 10) -> list[Source]:
    r=requests.get("https://export.arxiv.org/api/query",params={"search_query":f"all:{query}","start":0,"max_results":limit},headers=HEADERS,timeout=TIMEOUT)
    r.raise_for_status()
    root=ET.fromstring(r.text); ns={"a":"http://www.w3.org/2005/Atom"}; out=[]
    for e in root.findall("a:entry",ns):
        title=" ".join((e.findtext("a:title","",ns)).split())
        authors=[x.findtext("a:name","",ns) for x in e.findall("a:author",ns)]
        published=e.findtext("a:published","",ns)[:4]
        out.append(Source(title,authors,_year(published),None,e.findtext("a:id","",ns),
            " ".join(e.findtext("a:summary","",ns).split()),"arXiv","arXiv"))
    return out

def search_literature(query: str, limit: int = 20) -> list[Source]:
    per=max(1, min(10, (limit+2)//3)); found=[]
    errors=[]
    for fn in (search_openalex, search_crossref, search_arxiv):
        try: found.extend(fn(query,per))
        except requests.RequestException as e: errors.append(f"{fn.__name__}: {e}")
    unique={}
    for s in found:
        key=(s.doi or re.sub(r"\\W","",s.title.lower()))
        if key and key not in unique: unique[key]=s
    if not unique and errors: raise RuntimeError("All literature providers failed. "+"; ".join(errors))
    return list(unique.values())[:limit]
