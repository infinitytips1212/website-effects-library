import argparse, json
from pathlib import Path
from .pipeline import run_research
from .exports import export_project
from .evaluation import evaluate

def main():
    parser=argparse.ArgumentParser(prog="paper-orchestra",description="Infinity Paper Orchestra research workflow")
    sub=parser.add_subparsers(dest="cmd",required=True)
    r=sub.add_parser("research"); r.add_argument("question"); r.add_argument("--out",default="output")
    e=sub.add_parser("export"); e.add_argument("project"); e.add_argument("--format",choices=["markdown","latex","bibtex","json"],default="markdown"); e.add_argument("--out",default="output/paper.md")
    a=sub.add_parser("evaluate"); a.add_argument("project")
    args=parser.parse_args()
    if args.cmd=="research":
        p=run_research(args.question)
        Path(args.out).mkdir(parents=True,exist_ok=True)
        data=p.to_dict(); (Path(args.out)/"project.json").write_text(json.dumps(data,indent=2),encoding="utf-8")
        export_project(data,"markdown",str(Path(args.out)/"manuscript.md"))
        (Path(args.out)/"review.md").write_text(p.review,encoding="utf-8")
        (Path(args.out)/"citation-audit.md").write_text(p.citation_audit,encoding="utf-8")
        print(f"Project saved to {args.out}. Sources: {len(p.sources)}")
    elif args.cmd=="export":
        data=json.loads(Path(args.project).read_text(encoding="utf-8")); print(export_project(data,args.format,args.out))
    else:
        data=json.loads(Path(args.project).read_text(encoding="utf-8"))
        print(json.dumps(evaluate(data.get("manuscript",""),data.get("sources",[])),indent=2))
if __name__=="__main__": main()
