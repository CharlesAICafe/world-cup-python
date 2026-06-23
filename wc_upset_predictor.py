"""
wc_upset_predictor.py

Step 1 — Run BEFORE matches:
    python wc_upset_predictor.py --predict
    Fetches upcoming World Cup fixtures, asks Claude to pick
    top 3 upset candidates, saves to predictions.json

Step 2 — Run AFTER matches (same day or 2 days later):
    python wc_upset_predictor.py --results
    Fetches finished results, scores Claude's accuracy.

Setup:
    pip install requests anthropic python-dotenv
    .env file needs:
        FOOTBALL_API_KEY=your_key   # free: football-data.org/client/register
        ANTHROPIC_API_KEY=your_key  # console.anthropic.com
"""

import os, json, sys, requests
from datetime import date, timedelta
from pathlib import Path
from dotenv import load_dotenv
import anthropic

load_dotenv()

FOOTBALL_KEY = os.getenv("FOOTBALL_API_KEY")
ANTHROPIC_KEY = os.getenv("ANTHROPIC_API_KEY")
PREDICTIONS_FILE = Path("predictions.json")
BASE_URL = "https://api.football-data.org/v4"
HEADERS = {"X-Auth-Token": FOOTBALL_KEY}

FIFA_RANKINGS = {
    "Argentina": 1, "France": 2, "Belgium": 3, "England": 4,
    "Brazil": 5, "Portugal": 6, "Netherlands": 7, "Spain": 2,
    "Colombia": 9, "Germany": 14, "Morocco": 14, "Italy": 9,
    "USA": 13, "Croatia": 12, "Switzerland": 19, "Senegal": 20,
    "Iran": 20, "Norway": 22, "South Korea": 23, "Australia": 23,
    "Japan": 18, "Mexico": 16, "Uruguay": 17, "Turkey": 29,
    "Turkiye": 29, "Sweden": 25, "Austria": 26, "Tunisia": 34,
    "Scotland": 39, "Czechia": 40, "Canada": 43, "Ecuador": 44,
    "Ivory Coast": 52, "Cabo Verde": 67, "Cape Verde": 67,
    "Paraguay": 55, "Qatar": 56, "Saudi Arabia": 58, "Ghana": 60,
    "DR Congo": 62, "South Africa": 63, "Bosnia and Herzegovina": 64,
    "New Zealand": 85, "Panama": 72, "Uzbekistan": 74, "Haiti": 83,
    "Jordan": 87, "Curacao": 82, "Iraq": 70, "Algeria": 35,
}

def get_rank(name):
    return FIFA_RANKINGS.get(name, 50)

def fetch_matches(date_from, date_to, status=None):
    params = {"dateFrom": date_from, "dateTo": date_to}
    if status:
        params["status"] = status
    r = requests.get(f"{BASE_URL}/competitions/WC/matches",
                     headers=HEADERS, params=params, timeout=10)
    r.raise_for_status()
    return r.json().get("matches", [])

def format_fixture(m):
    home = m["homeTeam"]["name"]
    away = m["awayTeam"]["name"]
    return {
        "id": m["id"],
        "date": m["utcDate"][:10],
        "kickoff": m["utcDate"][11:16],
        "home": home, "away": away,
        "home_rank": get_rank(home),
        "away_rank": get_rank(away),
        "rank_gap": abs(get_rank(home) - get_rank(away)),
        "status": m["status"],
    }

def predict():
    today = date.today().isoformat()
    end = (date.today() + timedelta(days=2)).isoformat()
    print(f"Fetching upcoming World Cup fixtures ({today} to {end})...")
    raw = fetch_matches(today, end, status="SCHEDULED,TIMED")

    if not raw:
        print("No upcoming fixtures found.")
        return

    fixtures = [format_fixture(m) for m in raw]
    fixtures.sort(key=lambda f: f["rank_gap"], reverse=True)

    print(f"\nFound {len(fixtures)} upcoming fixtures:")
    for f in fixtures:
        print(f"  {f['date']} {f['kickoff']} UTC  "
              f"{f['home']} (#{f['home_rank']}) vs "
              f"{f['away']} (#{f['away_rank']})  gap={f['rank_gap']}")

    fixture_text = "\n".join(
        f"- {f['home']} (FIFA #{f['home_rank']}) vs {f['away']} (FIFA #{f['away_rank']}) "
        f"on {f['date']} at {f['kickoff']} UTC"
        for f in fixtures
    )

    prompt = f"""You are a football analyst. Upcoming World Cup 2026 fixtures:

{fixture_text}

Identify the top 3 matches most likely to produce upsets (lower-ranked team wins or draws).
Respond in EXACTLY this format, no preamble:

PICK 1: [home] vs [away] | [predicted result] | [confidence]% | [one sentence reason]
PICK 2: [home] vs [away] | [predicted result] | [confidence]% | [one sentence reason]
PICK 3: [home] vs [away] | [predicted result] | [confidence]% | [one sentence reason]"""

    print("\nAsking Claude to predict upsets...")
    client = anthropic.Anthropic(api_key=ANTHROPIC_KEY)
    resp = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=400,
        messages=[{"role": "user", "content": prompt}]
    )
    text = resp.content[0].text
    print("\nClaude says:")
    print(text)

    picks = []
    for line in text.strip().split("\n"):
        if line.startswith("PICK"):
            parts = line.split("|")
            if len(parts) >= 4:
                match = parts[0].split(":", 1)[1].strip()
                picks.append({
                    "match": match,
                    "prediction": parts[1].strip(),
                    "confidence": parts[2].strip(),
                    "reason": parts[3].strip(),
                })

    PREDICTIONS_FILE.write_text(
        json.dumps({"predicted_on": today, "fixtures": fixtures,
                    "claude_raw": text, "picks": picks}, indent=2),
        encoding="utf-8"
    )
    print(f"\nSaved to {PREDICTIONS_FILE}")
    print("Run --results after matches finish to check Claude's accuracy.")

def check_results():
    if not PREDICTIONS_FILE.exists():
        print("No predictions file. Run --predict first.")
        return

    data = json.loads(PREDICTIONS_FILE.read_text(encoding="utf-8"))
    fixtures = data["fixtures"]
    picks = data.get("picks", [])
    dates = sorted(set(f["date"] for f in fixtures))

    print(f"Fetching results for {dates[0]} to {dates[-1]}...")
    raw = fetch_matches(dates[0], dates[-1], status="FINISHED")

    if not raw:
        print("No finished matches yet — check back after kickoff.")
        return

    results = {}
    for m in raw:
        home = m["homeTeam"]["name"]
        away = m["awayTeam"]["name"]
        ft = m["score"]["fullTime"]
        hg = ft.get("home") or 0
        ag = ft.get("away") or 0
        winner = "home" if hg > ag else "away" if ag > hg else "draw"
        results[f"{home} vs {away}"] = {
            "score": f"{hg}-{ag}", "winner": winner,
            "home": home, "away": away,
            "home_rank": get_rank(home), "away_rank": get_rank(away),
        }

    print("\nFull results:")
    upsets = []
    for key, r in results.items():
        lower_is_home = r["home_rank"] > r["away_rank"]
        is_upset = (lower_is_home and r["winner"] in ("home","draw")) or \
                   (not lower_is_home and r["winner"] in ("away","draw"))
        tag = "  UPSET" if is_upset else ""
        print(f"  {r['home']} {r['score']} {r['away']}{tag}")
        if is_upset:
            upsets.append(key)

    print(f"\nClaude's predictions vs reality:")
    correct = 0
    for pick in picks:
        key = pick["match"]
        r = results.get(key)
        if not r:
            print(f"  {key} — result not available yet")
            continue
        pred = pick["prediction"].lower()
        actual = r["winner"]
        home_w = r["home"].lower().split()[0]
        hit = (("draw" in pred and actual == "draw") or
               (home_w in pred and actual == "home") or
               (actual == "away" and home_w not in pred and "draw" not in pred))
        tag = "CORRECT" if hit else "WRONG"
        if hit: correct += 1
        print(f"  {key}")
        print(f"    Claude: {pick['prediction']}  ({pick['confidence']})")
        print(f"    Result: {r['score']}  [{tag}]")

    if picks:
        print(f"\nAccuracy: {correct}/{len(picks)} = {correct/len(picks)*100:.0f}%")
    print(f"Total upsets detected: {len(upsets)}")

    data["results"] = results
    data["upsets"] = upsets
    PREDICTIONS_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Updated {PREDICTIONS_FILE}")

if __name__ == "__main__":
    if "--results" in sys.argv:
        check_results()
    elif "--predict" in sys.argv:
        predict()
    else:
        print("Usage:")
        print("  python wc_upset_predictor.py --predict   # run before kickoff")
        print("  python wc_upset_predictor.py --results   # run after matches end")
