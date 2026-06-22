"""
wc_scores.py — Live World Cup 2026 scores in Python
Charles AI Café · github.com/CharlesAICafe · @CharlesAICafe

Free API: football-data.org
Setup:
  1. Register free at https://www.football-data.org/client/register
  2. Create .env file with: FD_KEY=your_key_here
  3. pip install requests python-dotenv
  4. python wc_scores.py
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("FD_KEY")
if not KEY:
    raise ValueError(
        "FD_KEY not found.\n"
        "1. Register free at https://www.football-data.org/client/register\n"
        "2. Create a .env file with: FD_KEY=your_key_here"
    )

BASE = "https://api.football-data.org/v4"
HEADERS = {"X-Auth-Token": KEY}


def get_matches(status="LIVE"):
    """Fetch World Cup matches by status: LIVE, FINISHED, SCHEDULED"""
    resp = requests.get(
        f"{BASE}/competitions/WC/matches",
        params={"status": status},
        headers=HEADERS
    )
    resp.raise_for_status()
    return resp.json()["matches"]


def format_match(m):
    home = m["homeTeam"]["name"]
    away = m["awayTeam"]["name"]
    score = m["score"]["fullTime"]
    h_goals = score["home"] if score["home"] is not None else "-"
    a_goals = score["away"] if score["away"] is not None else "-"
    status = m["status"]
    return f"  {home:<20} {h_goals} – {a_goals}  {away:<20} [{status}]"


def main():
    print("\n⚽ WORLD CUP 2026 — LIVE SCORES")
    print("=" * 55)

    # Try live first, fall back to today's finished matches
    matches = get_matches("LIVE")
    if not matches:
        print("  No live matches right now. Showing today's results:\n")
        matches = get_matches("FINISHED")

    if not matches:
        print("  No matches found. Try SCHEDULED for upcoming fixtures.")
        return

    for m in matches:
        print(format_match(m))

    print("=" * 55)
    print(f"  {len(matches)} match(es) · football-data.org · free tier")
    print()


if __name__ == "__main__":
    main()
