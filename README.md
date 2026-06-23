# World Cup 2026 + Python ⚽🐍

Code from the **World Cup 2026 + Python** Shorts series on [Charles AI Café](https://www.youtube.com/@CharlesAICafe).

> New Short every Tuesday and Thursday until the Jul 19 final.

---

## Episodes

| Short | Topic | File | Status |
|---|---|---|---|
| WC-01 | Live scores in 5 lines | `wc_scores.py` | ✅ Live |
| WC-02 | Streamlit scoreboard app | coming soon | ✅ Live |
| WC-03 | Claude upset predictor | `wc_upset_predictor.py` | ✅ Live |
| WC-04 | Jun 25 picks — Turkey, Japan | `wc_upset_predictor.py` | coming |
| WC-05 | Japan vs Sweden breakdown | coming | coming |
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
# Edit .env — add FD_KEY and ANTHROPIC_API_KEY
```

---

## Scripts

### `wc_scores.py` — Live scores (WC-01)

Free. No Anthropic key needed.

```bash
python wc_scores.py
```

```
⚽ WORLD CUP 2026 — LIVE SCORES
=======================================================
  Japan                4 – 0  Tunisia              [FT]
  Netherlands          5 – 1  Sweden               [FT]
=======================================================
```

---

### `wc_upset_predictor.py` — Claude upset predictor (WC-03)

Needs both API keys. Costs ~$0.01 per run (Claude API).

```bash
# Step 1 — before kickoff: fetch fixtures, ask Claude
python wc_upset_predictor.py --predict
```

```
Found 6 upcoming fixtures:
  Scotland (rank 39) vs Brazil (rank 5)
  Bosnia (rank 64) vs Qatar (rank 56)
  Morocco (rank 14) vs Haiti (rank 83)

Claude's picks:
PICK 1: Scotland vs Brazil | Draw | 54% | Scotland's defensive shape can frustrate Brazil
PICK 2: Bosnia vs Qatar    | Upset| 61% | Bosnia's European quality edges Qatar
PICK 3: Morocco vs Haiti   | Win  | 74% | Morocco's pace too much for Haiti
```

```bash
# Step 2 — after matches finish: check Claude's accuracy
python wc_upset_predictor.py --results
```

```
Scotland vs Brazil → 0-0  — Claude said Draw   ✅
Bosnia vs Qatar    → 2-1  — Claude said Upset  ✅
Morocco vs Haiti   → 3-0  — Claude said Win    ✅

Claude accuracy: 3/3 (100%)
```

---

## API Keys Needed

| API | Cost | Link |
|---|---|---|
| football-data.org | Free forever | [Register here](https://www.football-data.org/client/register) |
| Anthropic Claude | ~$0.01/run | [console.anthropic.com](https://console.anthropic.com) |

---

## Channel

**Charles AI Café** — Learn it. Build it. Use it.
- YouTube: [@CharlesAICafe](https://www.youtube.com/@CharlesAICafe)
- GitHub: [CharlesAICafe](https://github.com/CharlesAICafe)
