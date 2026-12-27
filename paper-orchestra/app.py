import json, os, tempfile
import streamlit as st
from paper_orchestra.pipeline import run_research
from paper_orchestra.documents import extract_pdf
from paper_orchestra.exports import export_project
from paper_orchestra.evaluation import evaluate
from paper_orchestra.models import Source

st.set_page_config(page_title="Infinity Paper Orchestra",page_icon="📚",layout="wide")
st.title("Infinity Paper Orchestra")
st.caption("Research discovery · evidence synthesis · AI-assisted drafting · export")
st.warning("Research assistant, not an authority. Verify all claims and citations against original papers before relying on or submitting any output.")
with st.sidebar:
    st.header("Project settings")
    limit=st.slider("Maximum retrieved records",5,30,int(os.getenv("MAX_SOURCES","20")))
    st.write("AI drafting:", "Enabled" if os.getenv("OPENAI_API_KEY") else "No API key — evidence-first mode")
    st.caption("Set OPENAI_API_KEY in .env and restart Streamlit to enable model-assisted drafting.")
question=st.text_area("Research question or topic",height=110,placeholder="e.g. How do retrieval-augmented generation systems affect factual accuracy in clinical decision support?")
uploads=st.file_uploader("Add research PDFs (optional)",type=["pdf"],accept_multiple_files=True)
if st.button("Run research workflow",type="primary",disabled=not question.strip()):
    with st.spinner("Searching sources and running the research stages..."):
        try:
            extras=[]
            for f in uploads or []:
                with tempfile.NamedTemporaryFile(suffix=".pdf") as tmp:
                    tmp.write(f.getvalue()); tmp.flush(); extras.append(extract_pdf(tmp.name))
            project=run_research(question,extras,limit).to_dict()
            st.session_state["project"]=project
            st.success(f"Workflow completed. {len(project['sources'])} source records collected.")
        except Exception as e: st.error(f"Workflow could not complete: {e}")
p=st.session_state.get("project")
if p:
    st.divider(); st.subheader(p["title"])
    tabs=st.tabs(["Manuscript","Sources","Research brief","Peer review","Citation audit","Quality check","Export"])
    with tabs[0]:
        p["manuscript"]=st.text_area("Edit your manuscript",p["manuscript"],height=600)
    with tabs[1]:
        for i,s in enumerate(p["sources"],1):
            with st.expander(f"[{i}] {s['title']} ({s.get('year') or 'n.d.'})"):
                st.write("Authors:",", ".join(s.get("authors",[])) or "Not listed")
                st.write("DOI:",s.get("doi") or "Not listed")
                st.write("Provider:",s.get("provider"))
                st.write(s.get("abstract") or "No abstract available.")
                if s.get("url"): st.link_button("Open source",s["url"])
    with tabs[2]: st.markdown(p["evidence_brief"])
    with tabs[3]: st.markdown(p["review"])
    with tabs[4]: st.markdown(p["citation_audit"])
    with tabs[5]:
        report=evaluate(p["manuscript"],p["sources"]); st.metric("Heuristic checklist",f"{report['score']}%")
        st.json(report)
    with tabs[6]:
        for fmt,ext,mime in [("markdown","md","text/markdown"),("latex","tex","application/x-tex"),("bibtex","bib","application/x-bibtex"),("json","json","application/json")]:
            try:
                with tempfile.NamedTemporaryFile(mode="w+",suffix="."+ext,delete=False,encoding="utf-8") as tmp: path=tmp.name
                export_project(p,fmt,path)
                with open(path,"rb") as f: st.download_button(f"Download {fmt.upper()}",f.read(),file_name=f"paper.{ext}",mime=mime)
            except Exception as e: st.error(str(e))
        st.caption("LaTeX export is a starting point; review formatting and bibliography style for your target venue.")
