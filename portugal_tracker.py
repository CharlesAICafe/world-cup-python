"""
portugal_tracker.py — Track Ronaldo goals live with Python + AI
Charles AI Café · github.com/CharlesAICafe · @CharlesAICafe

From the Short: "King Ronaldo scored twice at 41. Python tracked every second 👑🇵🇹"
https://www.youtube.com/@CharlesAICafe

What this script does:
  - Polls the live Portugal score every 60 seconds (requests)
  - Timestamps every goal the moment it happens (datetime)
  - Asks Claude or ChatGPT for a one-line reaction after each goal
  - Saves everything to portugal.log

Setup:
  pip install requests python-dotenv anthropic openai
  .env file — add at least one AI key:
    FD_KEY=your_football_data_key        # free: football-data.org/client/register
    ANTHROPIC_API_KEY=your_key           # console.anthropic.com
    OPENAI_API_KEY=your_key              # platform.openai.com (optional)

Run:
  python portugal_tracker.py
"""

import os
import time
import logging
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# ── Config ────────────────────────────────────────────────────────────────────
FD_KEY           = os.getenv("FD_KEY")
ANTHROPIC_KEY    = os.getenv("ANTHROPIC_API_KEY")
OPENAI_KEY       = os.getenv("OPENAI_API_KEY")

POLL_INTERVAL    = 60          # seconds between score checks
TARGET_TEAM      = "Portugal"  # change to any team
LOG_FILE         = "portugal.log"
WC_COMPETITION   = "WC"

BASE_URL = "https://api.football-data.org/v4"
HEADERS  = {"X-Auth-Token": FD_KEY}

# ── Logging — saves to file AND prints to terminal ────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(message)s",
    datefmt="%H:%M:%S",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),
    ]
)
log = logging.getLogger("portugal")


# ── Step 1: requests — fetch live score ──────────────────────────────────────
def get_portugal_match():
    """Fetch the current live or most recent Portugal match."""
    if not FD_KEY:
        raise ValueError(
            "FD_KEY not set.\n"
            "Register free at https://www.football-data.org/client/register\n"
            "Then add FD_KEY=your_key to your .env file."
        )
    for status in ("LIVE", "IN_PLAY", "PAUSED", "FINISHED"):
        resp = requests.get(
            f"{BASE_URL}/competitions/{WC_COMPETITION}/matches",
            params={"status": status},
            headers=HEADERS,
            timeout=10,
        )
        resp.raise_for_status()
        matches = resp.json().get("matches", [])
        for m in matches:
            home = m["homeTeam"]["name"]
            away = m["awayTeam"]["name"]
            if TARGET_TEAM in (home, away):
                score = m["score"]["fullTime"]
                return {
                    "home":     home,
                    "away":     away,
                    "home_goals": score.get("home") or 0,
                    "away_goals": score.get("away") or 0,
                    "status":   m["status"],
                    "minute":   m.get("minute"),
                }
    return None


def score_string(match):
    return f"{match['home']} {match['home_goals']}-{match['away_goals']} {match['away']}"


# ── Step 2: datetime — timestamp every goal ───────────────────────────────────
def log_goal(match):
    """Log a goal with exact timestamp."""
    now    = datetime.now()
    stamp  = now.strftime("%H:%M:%S")
    score  = score_string(match)
    minute = f"[{match['minute']}']" if match.get("minute") else ""
    log.info("GOAL %s  %s  %s", minute, score, stamp)
    return stamp


# ── Step 3: AI reaction — Claude or ChatGPT ──────────────────────────────────
def ai_reaction(match):
    """Ask Claude or ChatGPT for a one-line reaction. Uses whichever key is set."""
    score  = score_string(match)
    minute = match.get("minute", "?")
    prompt = (
        f"Ronaldo just scored! Score: {score} [{minute}'] "
        f"Give me ONE punchy reaction sentence. Max 12 words. "
        f"Mention King Ronaldo or CR7."
    )

    # Try Claude first
    if ANTHROPIC_KEY:
        try:
            import anthropic
            client   = anthropic.Anthropic(api_key=ANTHROPIC_KEY)
            response = client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=60,
                messages=[{"role": "user", "content": prompt}],
            )
            text = response.content[0].text.strip()
            log.info("Claude: %s", text)
            return text
        except Exception as e:
            log.warning("Claude error: %s", e)

    # Fallback to ChatGPT
    if OPENAI_KEY:
        try:
            from openai import OpenAI
            client   = OpenAI(api_key=OPENAI_KEY)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                max_tokens=60,
                messages=[{"role": "user", "content": prompt}],
            )
            text = response.choices[0].message.content.strip()
            log.info("ChatGPT: %s", text)
            return text
        except Exception as e:
            log.warning("ChatGPT error: %s", e)

    log.warning("No AI key set — add ANTHROPIC_API_KEY or OPENAI_API_KEY to .env")
    return None


# ── Main loop ─────────────────────────────────────────────────────────────────
def main():
    log.info("portugal_tracker.py started — tracking %s", TARGET_TEAM)
    log.info("Polling every %ds · saving to %s", POLL_INTERVAL, LOG_FILE)

    last_score = None

    while True:
        try:
            match = get_portugal_match()

            if not match:
                log.info("No live %s match found. Retrying in %ds...",
                         TARGET_TEAM, POLL_INTERVAL)
                time.sleep(POLL_INTERVAL)
                continue

            current_score = (match["home_goals"], match["away_goals"])

            # First poll — just log current state
            if last_score is None:
                log.info("Tracking: %s  [%s]", score_string(match), match["status"])
                last_score = current_score

            # Goal detected — score changed since last poll
            elif current_score != last_score:
                log.info("")
                log_goal(match)
                ai_reaction(match)
                log.info("")
                last_score = current_score

            # Match finished
            if match["status"] == "FINISHED":
                log.info("FT: %s", score_string(match))
                log.info("All saved to %s", LOG_FILE)
                break

        except requests.exceptions.RequestException as e:
            log.warning("API error: %s — retrying in %ds", e, POLL_INTERVAL)

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
