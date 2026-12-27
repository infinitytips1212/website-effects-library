from paper_orchestra.evaluation import evaluate
from paper_orchestra.exports import bibtex, latex

def test_evaluation_flags_missing_inputs():
    result=evaluate("# Draft\n\n## Intro\nText.",[])
    assert result["word_count"] > 0
    assert result["score"] < 100

def test_bibtex_contains_doi():
    text=bibtex([{"title":"Example","doi":"10.1000/example","authors":["A Author"],"year":2024}])
    assert "10.1000/example" in text and "@article" in text

def test_latex_document_shell():
    text=latex({"title":"Test","manuscript":"# Heading\n\nBody","sources":[]})
    assert r"\\begin{document}" in text and "Heading" in text
