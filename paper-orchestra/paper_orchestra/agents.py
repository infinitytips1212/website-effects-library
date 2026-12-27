"""Role-separated research agents with optional OpenAI-compatible LLM backend."""
import os
from dotenv import load_dotenv
load_dotenv()

class Model:
    def __init__(self):
        self.key=os.getenv("OPENAI_API_KEY","").strip()
        self.model=os.getenv("OPENAI_MODEL","gpt-4.1-mini")
        self.base=os.getenv("OPENAI_BASE_URL") or None
    @property
    def enabled(self): return bool(self.key)
    def complete(self, system: str, user: str, max_tokens: int=2200) -> str:
        if not self.enabled: return ""
        from openai import OpenAI
        client=OpenAI(api_key=self.key,base_url=self.base)
        result=client.chat.completions.create(model=self.model,temperature=0.2,max_tokens=max_tokens,
            messages=[{"role":"system","content":system},{"role":"user","content":user}])
        return result.choices[0].message.content or ""

class ResearchAgents:
    def __init__(self): self.llm=Model()
    def planner(self, question: str) -> tuple[str,list[str]]:
        system="You are a rigorous academic research planner. Avoid inventing facts. Return a concise working title, then an outline with 5-7 sections."
        answer=self.llm.complete(system,question,900)
        if answer:
            lines=[x.strip("- •# ") for x in answer.splitlines() if x.strip()]
            return (lines[0][:180] if lines else question, lines[1:] or ["Introduction","Related Work","Methodology","Discussion","Limitations","Conclusion"])
        return question[:180],["Abstract","Introduction","Background and Related Work","Methodology","Evidence and Analysis","Discussion and Limitations","Conclusion"]
    def literature_analyst(self, question: str, sources: list[dict]) -> str:
        evidence=[]
        for i,s in enumerate(sources,1):
            abstract=s.get("abstract") or ""
            full=s.get("local_text") or ""
            if full: abstract += "\\nExtracted local PDF text (opening excerpt): "+full[:6000]
            evidence.append(f"[{i}] {s.get('title')} ({s.get('year') or 'n.d.'}); {s.get('venue','')}\\nDOI: {s.get('doi') or 'not listed'}\\nAbstract / extracted text: {abstract or 'No abstract or extracted text available.'}")
        material="\\n\\n".join(evidence)
        prompt=f"Research question: {question}\\n\\nRetrieved records:\\n{material}\\n\\nSynthesize themes, agreements, disagreements, methods, and evidence gaps. Cite records only by [number]. Explicitly distinguish metadata, abstracts, and extracted local PDF text."
        result=self.llm.complete("You are a critical literature-review analyst. Never infer findings absent from supplied text.",prompt,2600)
        if result: return result
        return "## Evidence inventory\\n\\n" + (material or "No literature records were retrieved.") + "\\n\\n## Evidence limitations\\n\\nMetadata and abstracts are not full-text evidence. Read the original papers before making claims about methods or results."
    def writer(self, question: str, title: str, outline: list[str], brief: str, sources: list[dict]) -> str:
        source_list="\\n".join(f"[{i}] {s.get('title')} ({s.get('year') or 'n.d.'}) DOI: {s.get('doi') or 'not listed'}" for i,s in enumerate(sources,1))
        prompt=f"Question: {question}\\nTitle: {title}\\nOutline: {outline}\\nEvidence brief:\\n{brief}\\nSources:\\n{source_list}\\nWrite a cautious research manuscript draft in Markdown. Cite only supplied sources as [n]. Do not invent results, sample sizes, methods, quotations, or bibliographic facts. Mark missing study-specific information as [AUTHOR INPUT REQUIRED]. Label it a draft."
        result=self.llm.complete("You are an academic writing assistant. Evidence fidelity is more important than fluency.",prompt,5000)
        if result: return result
        return f"# {title}\\n\\n> Working draft. Add verified methods, findings, and author analysis before scholarly use.\\n\\n## Research question\\n{question}\\n\\n## Evidence synthesis\\n{brief}\\n\\n## Proposed structure\\n"+"\\n".join(f"### {h}\\n[AUTHOR INPUT REQUIRED: develop this section from verified full-text evidence.]" for h in outline)
    def reviewer(self, manuscript: str) -> str:
        result=self.llm.complete("You are a demanding but constructive peer reviewer. Assess argument, evidence, methods, reproducibility, limitations, and clarity.",manuscript,1800)
        return result or "Automated review unavailable without OPENAI_API_KEY. Manually assess: research gap, method transparency, source quality, reproducibility, limitations, and claim-to-evidence alignment."
    def citation_auditor(self, manuscript: str, sources: list[dict]) -> str:
        import re
        cited=sorted(set(int(x) for x in re.findall(r"\\[(\\d+)\\]",manuscript)))
        invalid=[n for n in cited if n<1 or n>len(sources)]
        uncited=[i for i in range(1,len(sources)+1) if i not in cited]
        return f"Citation markers found: {cited or 'none'}.\\nInvalid source numbers: {invalid or 'none'}.\\nRetrieved sources not cited: {uncited or 'none'}.\\n\\nThis is a structural check only; it does not verify that a cited source supports the claim. Check every citation against the original publication."
