from dataclasses import asdict, dataclass, field
from typing import Any

@dataclass
class Source:
    title: str
    authors: list[str] = field(default_factory=list)
    year: int | None = None
    doi: str | None = None
    url: str | None = None
    abstract: str = ""
    venue: str = ""
    provider: str = ""
    local_text: str = ""
    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

@dataclass
class ResearchProject:
    question: str
    title: str
    outline: list[str]
    sources: list[Source]
    evidence_brief: str
    manuscript: str = ""
    review: str = ""
    citation_audit: str = ""
    def to_dict(self) -> dict[str, Any]:
        return {"question": self.question, "title": self.title, "outline": self.outline,
                "sources": [s.to_dict() for s in self.sources], "evidence_brief": self.evidence_brief,
                "manuscript": self.manuscript, "review": self.review, "citation_audit": self.citation_audit}
