"""
Sanctions & Adverse Media Triage Dashboard — Scope Note Only

This project is DELIBERATELY NOT BUILT as a functioning tool. This app displays the
scope note explaining why, rather than a demo. See SCOPE-NOTE.md for the full
reasoning: real sanctions/adverse-media screening requires licensed data this
personal project doesn't have access to, and fabricating a plausible-looking result
would be actively misleading, not illustrative.
"""

import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Sanctions & Adverse Media Triage Dashboard — Scoped, Not Built",
    page_icon="\U000026A0",
    layout="wide",
)

ROOT = Path(__file__).parent


def load(rel_path: str) -> str:
    p = ROOT / rel_path
    if not p.exists():
        return f"*(file not found: {rel_path})*"
    return p.read_text(encoding="utf-8")


st.title("Sanctions & Adverse Media Triage Dashboard")
st.caption("Shruti Agarwal — Compliance & Risk Practice")

st.error(
    "**This project is scoped but deliberately not built.** Real sanctions/adverse-"
    "media screening requires licensed data feeds a general-purpose LLM cannot "
    "substitute for. Rather than fabricate a plausible-looking demo result — which "
    "would be actively misleading — this repo documents the scope and the specific "
    "reason it's gated. See the full reasoning below.",
    icon="⚠️",
)

tab1, tab2 = st.tabs(["Scope Note", "Overview"])
with tab1:
    st.markdown(load("SCOPE-NOTE.md"))
with tab2:
    st.markdown(load("README.md"))

st.sidebar.markdown("### About")
st.sidebar.markdown(
    "This is the one project in the portfolio where 'show a working example' and "
    "'be honest about capability' are in direct conflict — honesty wins."
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    "[LinkedIn](https://www.linkedin.com/) &nbsp;|&nbsp; "
    "shrutiagarwal.new@gmail.com"
)
