from pathlib import Path
import re, json
from .models import ResearchProject

def bibtex(sources: list[dict]) -> str:
    rows=[]
    for i,s in enumerate(sources,1):
        key="source"+str(i)
        fields={"title":s.get("title",""),"author":" and ".join(s.get("authors",[])),
                "year":s.get("year") or "", "doi":s.get("doi") or "", "url":s.get("url") or ""}
        body=",\n".join(f"  {k} = {{{str(v).replace('{','').replace('}','')}}}" for k,v in fields.items() if v)
        rows.append(f"@article{{{key},\n{body}\n}}")
    return "\n\n".join(rows)

def latex(project: dict) -> str:
    def esc(s): return str(s).replace("\\","\\textbackslash{}").replace("&","\\&").replace("%","\\%").replace("$","\\$").replace("#","\\#").replace("_","\\_")
    body=project.get("manuscript","")
    lines=[]
    for line in body.splitlines():
        if line.startswith("# "): lines += ["\\section*{"+esc(line[2:])+"}"]
        elif line.startswith("## "): lines += ["\\section{"+esc(line[3:])+"}"]
        elif line.startswith("### "): lines += ["\\subsection{"+esc(line[4:])+"}"]
        elif line.startswith("- "): lines += ["\\begin{itemize}","\\item "+esc(line[2:]),"\\end{itemize}"]
        elif line.strip(): lines += [esc(line),"\\par"]
    refs=project.get("sources",[])
    bib="\n".join(f"\\bibitem{{source{i}}} {esc(s.get('title',''))}. {esc(', '.join(s.get('authors',[])))}. {esc(s.get('year') or '')}. DOI: {esc(s.get('doi') or 'not listed')}." for i,s in enumerate(refs,1))
    return "\n".join([r"\\documentclass[12pt]{article}",r"\\usepackage[margin=1in]{geometry}",r"\\usepackage[T1]{fontenc}",r"\\begin{document}",r"\\title{"+esc(project.get("title","Research draft"))+"}",r"\\maketitle",*lines,r"\\begin{thebibliography}{99}",bib,r"\\end{thebibliography}",r"\\end{document}"])

def save_project(project: dict, out: str):
    p=Path(out); p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(project,indent=2,ensure_ascii=False),encoding="utf-8"); return str(p)

def export_project(project: dict, fmt: str, out: str):
    p=Path(out); p.parent.mkdir(parents=True,exist_ok=True)
    if fmt=="markdown": data=project.get("manuscript","")
    elif fmt=="bibtex": data=bibtex(project.get("sources",[]))
    elif fmt=="latex": data=latex(project)
    elif fmt=="json": data=json.dumps(project,indent=2,ensure_ascii=False)
    else: raise ValueError("format must be markdown, bibtex, latex, or json")
    p.write_text(data,encoding="utf-8"); return str(p)
