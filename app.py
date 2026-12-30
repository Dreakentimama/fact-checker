from pathlib import Path
import streamlit as st
from checker import check

FIXTURES = Path(__file__).parent / "fixtures"
st.set_page_config(page_title="Fact Checker", layout="wide")
st.title("Fact Checker")

left, right = st.columns(2)
source = left.text_area("Source document", (FIXTURES / "source.txt").read_text(), height=150)
answer = right.text_area("AI answer to check", (FIXTURES / "answer.txt").read_text(), height=150)
threshold = st.slider("How many words must match", 0.3, 1.0, 0.6)

report = check(answer, source, threshold)
good = sum(r["verdict"] == "supported" for r in report)
st.metric("Supported claims", f"{good}/{len(report)}")
for r in report:
    box = {"supported": st.success, "number mismatch": st.warning, "unsupported": st.error}[r["verdict"]]
    box(f"**{r['verdict'].upper()}** · {r['claim']}\n\nClosest source line: {r['evidence']} (match {r['score']:.0%})")
