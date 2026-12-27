import re

def evaluate(manuscript: str, sources: list[dict]) -> dict:
    words=len(re.findall(r"\\b[\\w'-]+\\b",manuscript))
    headings=len(re.findall(r"(?m)^#{1,3}\\s+",manuscript))
    citations=re.findall(r"\\[(\\d+)\\]",manuscript)
    invalid=[int(x) for x in citations if int(x)<1 or int(x)>len(sources)]
    checks={
      "Has title": bool(re.search(r"(?m)^#\\s+\\S",manuscript)),
      "Has section structure": headings>=3,
      "Has references or citations": bool(citations),
      "No out-of-range citation numbers": not invalid,
      "Contains limitations discussion": "limitation" in manuscript.lower(),
      "Contains author-input markers to resolve": "[AUTHOR INPUT REQUIRED]" not in manuscript,
      "Draft has substantive length": words>=500,
    }
    return {"word_count":words,"heading_count":headings,"citation_count":len(citations),"checks":checks,
            "score":round(sum(checks.values())/len(checks)*100),"invalid_citations":invalid,
            "notice":"Heuristic checklist only; not a scientific validity, plagiarism, or publication-readiness assessment."}
