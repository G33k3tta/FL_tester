# Report data schema

Save one JSON object with this shape. Extra fields are allowed, but never include credentials.

```json
{
  "scenario": {"title": "", "url": "", "mode": "auto", "requestedTurns": 6, "completedTurns": 0},
  "opening": "",
  "categories": ["Header & Tracker", "Player Agency"],
  "turns": [
    {
      "number": 1,
      "playerInput": "",
      "response": "",
      "scores": {"Player Agency": 92},
      "details": {"Player Agency": {"score": 92, "reason": "", "evidence": "", "suggestedFix": ""}},
      "flags": [{"category": "", "text": "", "fix": "", "severity": "minor"}],
      "scenarioAdherence": {"score": 100, "summary": "", "violations": []},
      "severity": "none",
      "overallPass": true
    }
  ],
  "architecture": {
    "score": 0,
    "confidence": "high",
    "summary": "",
    "subScores": {"premise": 0, "characterEngine": 0, "conflict": 0, "npcGoals": 0, "replayability": 0, "progression": 0, "stateTracking": 0, "lore": 0, "sceneGen": 0},
    "weaknesses": [],
    "redFlags": []
  },
  "priorityFixes": [""],
  "notes": []
}
```

The report generator calculates per-category averages and overall averages from `turns`. Use `null` rather than an invented score when architecture could not be assessed.
