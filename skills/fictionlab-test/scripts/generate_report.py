#!/usr/bin/env python3
import argparse, html, json
from pathlib import Path

RULES = {"Header & Tracker", "Player Agency", "Pacing", "NPC Autonomy", "NPC Knowledge Control", "Format Discipline", "Drift Control"}

def esc(value):
    return html.escape("" if value is None else str(value))

def clamp(value):
    try: return max(0, min(100, round(float(value))))
    except (TypeError, ValueError): return None

def main():
    ap = argparse.ArgumentParser(description="Generate a standalone FictionLab test report")
    ap.add_argument("input_json")
    ap.add_argument("output_html")
    args = ap.parse_args()
    data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    turns = data.get("turns") or []
    category_values = {}
    for turn in turns:
        for name, raw in (turn.get("scores") or {}).items():
            score = clamp(raw)
            if score is not None: category_values.setdefault(name, []).append(score)
    averages = {k: round(sum(v) / len(v)) for k, v in category_values.items() if v}
    overall = round(sum(averages.values()) / len(averages)) if averages else 0
    hard = {k:v for k,v in averages.items() if k in RULES}
    worst_name, worst_score = min(hard.items(), key=lambda x:x[1]) if hard else ("Not assessed", None)
    passed = bool(hard) and all(v >= 70 for v in hard.values()) and all(t.get("overallPass") is not False for t in turns)
    scenario = data.get("scenario") or {}
    architecture = data.get("architecture") or {}
    cards = "".join(f'<div class="metric"><span>{esc(k)}</span><strong class="{("pass" if v >= 70 else "fail")}">{v}</strong></div>' for k,v in averages.items())
    turn_html = ""
    for turn in turns:
        detail_rows = "".join(f"<tr><td>{esc(k)}</td><td>{esc((v or {}).get('score'))}</td><td>{esc((v or {}).get('reason'))}</td><td>{esc((v or {}).get('evidence'))}</td><td>{esc((v or {}).get('suggestedFix'))}</td></tr>" for k,v in (turn.get("details") or {}).items())
        turn_html += f'''<section><h2>Turn {esc(turn.get("number"))} <span class="pill">{esc(turn.get("severity", "none"))}</span></h2><h3>Player</h3><pre>{esc(turn.get("playerInput"))}</pre><h3>Scenario reply</h3><pre>{esc(turn.get("response"))}</pre><table><thead><tr><th>Category</th><th>Score</th><th>Reason</th><th>Evidence</th><th>Suggested fix</th></tr></thead><tbody>{detail_rows}</tbody></table></section>'''
    fixes = "".join(f"<li>{esc(x)}</li>" for x in (data.get("priorityFixes") or [])) or "<li>No priority fixes recorded.</li>"
    subs = "".join(f"<li><span>{esc(k)}</span><strong>{esc(v)}</strong></li>" for k,v in (architecture.get("subScores") or {}).items())
    doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(scenario.get('title') or 'FictionLab')} — Test Report</title><style>
    :root{{--ink:#171a21;--muted:#667085;--paper:#f4f1ea;--card:#fff;--accent:#6d4aff;--good:#157f3d;--bad:#b42318}}*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:15px/1.5 system-ui,sans-serif}}main{{max-width:1100px;margin:auto;padding:42px 22px}}header,section{{background:var(--card);border:1px solid #ded9cf;border-radius:18px;padding:26px;margin-bottom:18px;box-shadow:0 6px 24px #1b18250b}}h1{{font-size:34px;margin:0 0 4px}}h2{{margin-top:0}}.sub{{color:var(--muted)}}.summary{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:22px}}.summary div,.metric{{padding:14px;border-radius:12px;background:#f7f5fb}}.summary strong,.metric strong{{display:block;font-size:24px}}.metrics{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px}}.metric span{{color:var(--muted)}}.pass{{color:var(--good)}}.fail{{color:var(--bad)}}.pill{{font-size:12px;background:#eee9ff;color:#5638cc;padding:4px 9px;border-radius:999px;vertical-align:middle}}pre{{white-space:pre-wrap;background:#f8f7f3;padding:14px;border-radius:10px;border:1px solid #e7e2d9}}table{{width:100%;border-collapse:collapse;font-size:13px}}th,td{{text-align:left;vertical-align:top;padding:9px;border-bottom:1px solid #ece8e0}}th{{color:var(--muted)}}ul.score-list{{list-style:none;padding:0}}ul.score-list li{{display:flex;justify-content:space-between;padding:7px 0;border-bottom:1px solid #eee}}@media(max-width:700px){{table{{display:block;overflow-x:auto}}h1{{font-size:27px}}}}
    </style></head><body><main><header><div class="sub">FictionLab Tester · Codex-native report</div><h1>{esc(scenario.get('title') or 'Untitled scenario')}</h1><div class="sub">Mode: {esc(scenario.get('mode','auto'))} · Turns: {len(turns)} · No API key used</div><div class="summary"><div>Verdict<strong class="{'pass' if passed else 'fail'}">{'PASS' if passed else 'FAIL'}</strong></div><div>Average<strong>{overall}</strong></div><div>Weakest hard rule<strong>{esc(worst_name)}{'' if worst_score is None else ' · '+str(worst_score)}</strong></div><div>Architecture<strong>{esc(architecture.get('score','—'))}</strong></div></div></header><section><h2>Category averages</h2><div class="metrics">{cards}</div></section><section><h2>Priority fixes</h2><ol>{fixes}</ol></section><section><h2>Architecture</h2><p>{esc(architecture.get('summary'))}</p><ul class="score-list">{subs}</ul></section>{turn_html}</main></body></html>'''
    out = Path(args.output_html)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    print(out.resolve())

if __name__ == "__main__":
    main()
