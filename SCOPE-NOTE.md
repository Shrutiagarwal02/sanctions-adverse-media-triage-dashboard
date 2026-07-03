# Sanctions & Adverse Media Triage Dashboard — Scoped, Not Built

**Status: intentionally not built as a functioning tool.** This repo documents the
scope and the specific reason it's gated, rather than shipping a demo.

## What it would do

A workflow that would ingest a client/counterparty name and structure a preliminary
adverse-media and sanctions-exposure summary to support first-pass screening ahead of
formal compliance sign-off.

## Why there's no sample output here

Every other project in this portfolio includes a real, run prompt and a real sample
output — that pattern is deliberately broken here. Generating a plausible-looking
"sanctions screening result" or "adverse media hit" from a general-purpose LLM would
require either:

1. **Fabricating a realistic-looking result** — which would be actively misleading,
   since it would look like genuine sanctions screening output while having no
   connection to any actual licensed watchlist data, or
2. **Running a real name against no real database** — which risks the LLM
   hallucinating names, missing recent listings, or inventing plausible-sounding but
   false adverse-media hits, presented with the same false confidence as a genuine
   result.

Both outcomes are worse than not building the demo. This is the one project in the
portfolio where "show a working example" and "be honest about capability" are in
direct conflict, so honesty wins.

## What would need to be true before this gets built

- Access to a **licensed screening data source** (e.g., Refinitiv World-Check, Dow
  Jones Risk & Compliance, LexisNexis WorldCompliance) — a general-purpose LLM cannot
  substitute for this, ever, regardless of prompt design.
- If built, the AI's role would be scoped narrowly to **structuring and summarizing
  results a human has already retrieved from a licensed source** — never performing
  the sanctions check itself.
- Any demo or CV description would need this limitation stated up front, not as a
  footnote.

## How to talk about this in an interview

> "I scoped a sanctions and adverse-media triage tool but deliberately didn't build a
> demo for it, because doing so responsibly would require licensed screening data I
> don't have access to as a personal project — and building a fake version would be
> actively misleading. I'd rather show you I know where that line is than paper over
> it with a plausible-looking demo."

This is a stronger answer than a demo would be, for the right interviewer.
