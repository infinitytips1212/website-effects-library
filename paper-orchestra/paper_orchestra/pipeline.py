from dataclasses import asdict
from .retrieval import search_literature
from .agents import ResearchAgents
from .models import ResearchProject, Source

def run_research(question: str, extra_sources: list[Source] | None=None, limit: int=20) -> ResearchProject:
    if not question.strip(): raise ValueError("Research question cannot be empty.")
    sources=(extra_sources or []) + search_literature(question,limit)
    agents=ResearchAgents()
    title,outline=agents.planner(question)
    records=[s.to_dict() for s in sources]
    brief=agents.literature_analyst(question,records)
    manuscript=agents.writer(question,title,outline,brief,records)
    review=agents.reviewer(manuscript)
    audit=agents.citation_auditor(manuscript,records)
    return ResearchProject(question,title,outline,sources,brief,manuscript,review,audit)
