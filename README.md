# World Cup 2026 + Python ⚽

Code from the **World Cup Python Shorts** series on [Charles AI Café](https://www.youtube.com/@CharlesAICafe).

## Episodes

| Short | Topic | File |
|---|---|---|
| WC-01 | Live scores in 5 lines | `wc_scores.py` |
| WC-02 | Claude predicts the winner | coming Thu Jun 26 |
| WC-03 | Group stage table | coming Jul 1 |
| WC-04 | Top scorers leaderboard | coming Jul 3 |

## Quick Start

```bash
# 1. Clone
git clone https://github.com/CharlesAICafe/world-cup-python
cd world-cup-python

# 2. Install
pip install -r requirements.txt

# 3. Get your free API key
# Register at https://www.football-data.org/client/register

# 4. Add your key
cp .env.example .env
# Edit .env and add your key: FD_KEY=your_key_here

# 5. Run
python wc_scores.py
```

## Example Output

```
⚽ WORLD CUP 2026 — LIVE SCORES
=======================================================
  Argentina            4 – 0  Austria              [FT]
  Japan                4 – 0  Tunisia              [FT]
  Spain                4 – 0  Saudi Arabia         [FT]
  Netherlands          5 – 1  Sweden               [FT]
=======================================================
  4 match(es) · football-data.org · free tier
```

## API Used

[football-data.org](https://www.football-data.org) — free tier includes:
- World Cup 2026 ✓
- Match results and live scores
- Standings, top scorers, fixtures
- 10 requests/minute

## Channel

**Charles AI Café** — Learn it. Build it. Use it.
- YouTube: [@CharlesAICafe](https://www.youtube.com/@CharlesAICafe)
- GitHub: [CharlesAICafe](https://github.com/CharlesAICafe)

> New World Cup + Python Short every Tuesday and Thursday until the Jul 19 final.
