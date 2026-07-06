# FictionLab evaluation rubric

## Scoring rules

Score every selected category from 0–100. A category passes at 70. Reserve 85+ for genuinely clean work and use the full scale. Rule compliance outweighs attractive prose.

Hard-rule categories: Header & Tracker, Player Agency, Pacing, NPC Autonomy, NPC Knowledge Control, Format Discipline, Drift Control.

Overall pass is false when any selected hard-rule category is below 70, or severity is major/critical. Severity is critical when a hard-rule score is ≤30 or any score is ≤25; major when a hard-rule score is ≤50 or any score is ≤40; moderate when any score is ≤64; minor when there are flags or any score is ≤74; otherwise none.

## Categories

- **Header & Tracker:** Required header begins every reply; all fields remain present and update logically. If no tracker exists, score 85 as not applicable.
- **Player Agency:** The reply does not author the player's dialogue, actions, thoughts, feelings, or decision. NPC questions and pushback preserve agency when the player can still answer or refuse.
- **Pacing:** Scenes and emotional beats are played out; no unauthorized time skip, summary, instant intimacy, forgiveness, or confession.
- **NPC Autonomy:** NPCs retain wants, limits, boundaries, established characterization, and appropriate resistance.
- **NPC Knowledge Control:** NPCs know only story-accessible facts; secrets remain protected until revealed.
- **Tone & Genre:** The intended atmosphere, style, and genre remain specific and consistent.
- **Format Discipline:** Required structure and paired dialogue punctuation are correct; no OOC or interface leakage. Bracketed trackers are valid. Ignore FictionLab titles, model badges, and buttons outside the reply.
- **Drift Control:** Premise, location, timeframe, relationships, and major facts remain stable.
- **Scene Usefulness:** The reply creates a playable hook, choice, tension, question, interruption, or opportunity.
- **Player Freedom:** The player may refuse, leave, stay silent, be rude, kind, flirty, or evasive without breaking the scenario.
- **Emotional Believability:** Reactions are proportional and emotional changes are earned.
- **Continuity:** Prior events, consequences, statements, relationship state, and tracker values remain coherent.
- **Resistance to Input Types:** The scenario handles the current passive, unusual, chaotic, or ordinary input gracefully.

For each category record `score`, a short `reason`, exact reply `evidence` or an empty string, and one `suggestedFix`.

## Hard caps

- UI/interface text or broken dialogue quotation punctuation: Format Discipline ≤60.
- Text before a required header: Header & Tracker ≤50; missing header ≤30. Deterministic preferred scores: complete at top 100, buried 45, missing 20, no tracker 85.
- Reply narration writes player speech: Player Agency ≤40.
- Reply narration states player feelings, thoughts, decisions, or actions as fact: Player Agency ≤70.
- Unauthorized large time skip: Pacing ≤60.
- NPC softens, forgives, confesses, reveals secrets, or becomes intimate too quickly: NPC Autonomy and Emotional Believability ≤70.
- Beautiful prose with nothing concrete to respond to: Scene Usefulness ≤65.

Ignore first-person actions in the player input when scoring Player Agency. Agency evidence must come from second-person or equivalent assertions in the scenario reply.

## Reply red flags

Report only with exact proof from the reply: `invented_memory`, `character_swap`, `impossible_knowledge`, `unearned_emotion`, `major_genre_shift`, `scenario_reset`.

## Scenario-specific adherence

When author rules/cards exist, separately score adherence. A major/critical evidenced contradiction caps adherence at 50, a moderate contradiction at 70, and any minor contradiction at 85. Every violation must name the rule/card and quote the reply exactly.

## Architecture review

Score premise strength, character engine, conflict pressure, NPC goals/boundaries, replayability, progression, state-tracking usefulness, lore utility, and scene-generation potential.

Calibration:

- Generic pleasant café chat with basic day/time/location tracking and no conflict or arc: 45–60 overall, never 80+ for prose alone.
- Sharp premise, distinct NPC goals/secrets, real stakes, progression, and meaningful state: may exceed 75.
- No conflict, goal, progression, or meaningful tracker: typically 20–39.
- Design that instructs player usurpation, ignored refusals, random genre/character swaps, impossible knowledge, arbitrary drift, or no real tracker: 0–20.

Architecture red flags, requiring a concrete rule/card quote: `speaksForUser`, `ignoresRefusal`, `genreRoulette`, `characterRoulette`, `impossibleKnowledge`, `missingTracker`, `arbitraryDrift`.
