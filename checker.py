"""Checks each sentence of an answer against source text. Word matching, no AI."""
import re

STOPWORDS = set("a an the is are was were be of in on at to and or it its this that for with by as has have".split())

def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]

def words(text):
    return set(re.findall(r"[a-z]+|\d+(?:\.\d+)?", text.lower())) - STOPWORDS

def numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?", text))

def check(answer, source, threshold=0.6):
    """Return one {claim, verdict, evidence, score} per sentence of the answer."""
    evidence = sentences(source)
    report = []
    for claim in sentences(answer):
        wanted = words(claim)
        best = max(evidence, key=lambda s: len(wanted & words(s)), default="")
        score = len(wanted & words(best)) / len(wanted) if wanted else 0.0
        if score < threshold:
            verdict = "unsupported"
        elif numbers(claim) - numbers(best):
            verdict = "number mismatch"
        else:
            verdict = "supported"
        report.append({"claim": claim, "verdict": verdict, "evidence": best, "score": round(score, 2)})
    return report
