# World Cup 2026 + Python ⚽🐍

Code from the **World Cup 2026 + Python** Shorts series on [Charles AI Café](https://www.youtube.com/@CharlesAICafe).

> New Short every match day until the Jul 19 final. Learn it. Build it. Use it.

---

## Episodes

| Short | Topic | File | Status |
|---|---|---|---|
| WC-01 | Live scores in 5 lines | `wc_scores.py` | ✅ Live |
| WC-02 | Streamlit scoreboard app | coming soon | ✅ Live |
| WC-03 | Claude upset predictor | `wc_upset_predictor.py` | ✅ Live |
| WC-B1 | Scotland vs Brazil — live tracker | `portugal_tracker.py` | ✅ Live |
| WC-B2 | Canada 6-0 — goal alerts | `portugal_tracker.py` | ✅ Live |
| WC-B3 | Golden Boot race — pandas | coming soon | ✅ Live |
| WC-B4 | King Ronaldo brace at 41 | `portugal_tracker.py` | ✅ Live |
| More... | Every match day | | |

---

## Quick Start

```bash
# 1. Clone
git clone https://github.com/CharlesAICafe/world-cup-python
cd world-cup-python

# 2. Install
pip install -r requirements.txt

# 3. Add your API keys
cp .env.example .env
# Edit .env — add FD_KEY and at least one AI key
```

---

## Scripts

### `wc_scores.py` — Live scores (WC-01)

Free. No AI key needed.

```bash
python wc_scores.py
```

```
⚽ WORLD CUP 2026 — LIVE SCORES
=======================================================
  Portugal             5 – 0  Uzbekistan           [FT]
  Canada               6 – 0  Qatar                [FT]
=======================================================
```

---

### `wc_upset_predictor.py` — Claude upset predictor (WC-03)

Needs both `FD_KEY` and `ANTHROPIC_API_KEY`. Costs ~$0.01 per run.

```bash
# Step 1 — before kickoff
python wc_upset_predictor.py --predict

# Step 2 — after matches finish
python wc_upset_predictor.py --results
```

```
Claude's picks:
PICK 1: Scotland vs Brazil | Draw | 54% | Scotland's shape can frustrate Brazil
PICK 2: Bosnia vs Qatar    | Upset| 61% | Bosnia's quality edges Qatar

Accuracy: 2/2 (100%)
```

---

### `portugal_tracker.py` — Live goal tracker + AI reaction (WC-B4)

From the Short: **"King Ronaldo scored twice at 41. Python tracked every second 👑🇵🇹"**

Needs `FD_KEY` + `ANTHROPIC_API_KEY` or `OPENAI_API_KEY`.

Teaches:
- `requests` — fetch live scores every 60 seconds
- `datetime` — timestamp every goal the moment it happens
- Claude / ChatGPT API — one-line AI reaction after each goal

```bash
python portugal_tracker.py
```

```
21:06:01  portugal_tracker.py started — tracking Portugal
21:06:01  Tracking: Portugal 0-0 Uzbekistan  [IN_PLAY]

21:12:14  GOAL [6'] Portugal 1-0 Uzbekistan  21:12:14
21:12:14  Claude: 41 years old. 6 World Cups. The King is back.

21:45:33  GOAL [39'] Portugal 3-0 Uzbekistan  21:45:33
21:45:33  Claude: SIU at 41. No one does it like King Ronaldo.

22:51:00  FT: Portugal 5-0 Uzbekistan
22:51:00  All saved to portugal.log
```

> Change `TARGET_TEAM = "Portugal"` to track any team in the tournament.

---

## API Keys

| API | Cost | Link |
|---|---|---|
| football-data.org | Free forever | [Register here](https://www.football-data.org/client/register) |
| Anthropic Claude | ~$0.01/run | [console.anthropic.com](https://console.anthropic.com) |
| OpenAI ChatGPT | ~$0.01/run | [platform.openai.com](https://platform.openai.com) (optional) |

---

## Channel

**Charles AI Café** — Learn it. Build it. Use it.
- YouTube: [@CharlesAICafe](https://www.youtube.com/@CharlesAICafe)
- GitHub: [CharlesAICafe](https://github.com/CharlesAICafe)
