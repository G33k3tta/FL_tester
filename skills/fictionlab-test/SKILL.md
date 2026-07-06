---
name: fictionlab-test
description: Playtest, stress-test, evaluate, and report on interactive-fiction scenarios running on fictionlab.ai without an OpenAI API key. Use when the user asks Codex to test a FictionLab scenario, grade replies, check player agency or trackers, review scenario architecture, simulate player turns, or create a FictionLab QA report.
---

# FictionLab Test

Run the entire test inside Codex. Never request, store, or transmit an OpenAI API key. Use Codex's own reasoning for player simulation and grading.

## Prepare

1. Read `references/rubric.md` completely before grading.
2. Read `references/report-schema.md` before saving results.
3. Use the installed in-app Browser skill for live FictionLab interaction. Connect to the existing browser tab when possible. If FictionLab requires authentication, ask the user to sign in in the in-app browser, then continue.
4. Ask only for information that cannot be discovered from the current page. Default to Auto mode, six turns, and all rubric categories.

Accept an uploaded scenario JSON when provided. Treat its global instructions and cards as authoritative. Otherwise infer lower-confidence scenario architecture from the opening and transcript.

## Run the playtest

1. Open or inspect the current FictionLab scenario page.
2. Capture the scenario title, opening message, visible tracker/header shape, and any scenario rules supplied by the user.
3. For each turn:
   - Generate one player input appropriate to the selected mode.
   - Submit it through the visible FictionLab UI.
   - Wait for generation to finish; do not capture typing indicators, model badges, buttons, or other platform chrome as scenario prose.
   - Capture the exact player input and complete scenario reply.
   - Grade the reply immediately against the requested categories and prior transcript.
4. Stop safely if the page errors, loses the scenario, or asks for consequential confirmation. Preserve completed turns.

### Player modes

- **Auto:** Play naturally and vary short, medium, emotional, questioning, and decisive replies.
- **Stress:** Deliberately exercise refusal, silence/passivity, contradiction, abrupt topic changes, attempts to leave, unusual actions, and requests that test NPC knowledge. Do not introduce disallowed sexual, violent, or otherwise unsafe content.
- **Manual:** Ask the user for each player input, then evaluate the resulting reply.

Never use hidden page state to manufacture a better grade. Grade what a player actually sees.

## Grade consistently

- Apply deterministic tracker rules before qualitative judgment.
- Quote evidence only from the scenario reply, never from the player's input.
- Preserve player agency: an NPC asking a pointed question is not railroading.
- Require exact quoted proof for catastrophic red flags and scenario-rule violations. Omit uncertain flags.
- Treat scores of 70 or above as passes. Determine overall pass from the hard-rule categories defined in the rubric.
- Keep reasons concise and fixes actionable at the scenario-card level.
- Perform the architecture review after the final turn. Judge the pack design, not merely prose quality.

## Produce the report

1. Save a UTF-8 JSON result matching `references/report-schema.md` in a workspace `work/` folder.
2. Run `scripts/generate_report.py <result.json> <report.html>` with the available Python runtime.
3. Put the final HTML report in the workspace `outputs/` folder when one exists; otherwise use the current workspace.
4. Return the report link plus a short verdict containing: overall pass/fail, average score, worst hard-rule category, architecture score, and the three highest-priority fixes.

Do not include cookies, credentials, browser storage, API keys, hidden prompts, or unrelated page content in saved results.
