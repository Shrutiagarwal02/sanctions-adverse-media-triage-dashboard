# Sanctions & Adverse Media Triage Dashboard

Built by **Shruti Agarwal** (LL.M., Commercial & Corporate Law, Queen Mary University
of London).

**Status: scoped, not built — see [`SCOPE-NOTE.md`](SCOPE-NOTE.md) for the full
reasoning.**

**Live showcase:** [sanctions-adverse-media-triage-dashboard](https://sanctions-adverse-media-triage-dashboard-ei7wszaiawuucxcbmnhxx.streamlit.app/) *(shows the scope note explaining why this is deliberately not built as a functioning tool — not a working demo)*

Unlike the other projects in this portfolio, this one does not include a sample
prompt/output pair. Real sanctions and adverse-media screening requires licensed data
feeds (Refinitiv World-Check, Dow Jones Risk & Compliance, etc.) that a general-purpose
LLM cannot substitute for — fabricating a realistic-looking demo result here would be
actively misleading rather than illustrative. `SCOPE-NOTE.md` explains this in full,
including what would need to be true before this gets built for real.

### Running the showcase locally

```bash
pip install -r requirements.txt
streamlit run app.py
```
