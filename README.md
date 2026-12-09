# The Funniest Thing Your Phone Would Say

[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/udinudin893/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/udinudin893/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the [make.fun](https://make.fun) competition
**"The Funniest Thing Your Phone Would Say"** — one line, in the phone's own voice.

> You check me 147 times a day, then ask why I'm dead by lunch. I'm not a battery problem. I'm a you problem.

## How it works

`main.py` (pure Python standard library — `os` and `sys` only, no dependencies)
writes the winning line to `/output/entry.txt`. The line is 107 characters,
inside the competition gate of 1–200 characters of UTF-8 text.

```bash
python3 main.py
cat /output/entry.txt
```

## How the line was picked

Three candidate lines were drafted from the brief, then scored 0–100 by a
panel of two independent judges (Gemini was unavailable — HTTP 403 from the
sandbox — so the panel ran on OpenRouter and Groq):

| Candidate | OpenRouter | Groq | Avg |
|---|---|---|---|
| A — alarm gratitude ("2,190 mornings… attitude problem") | 78 | 68 | 73 |
| B — concert storage ("47 videos… wasn't even invited") | 85 | 77 | 81 |
| **C — battery blame ("I'm a you problem")** | **90** | **86** | **88** |

The winning line was submitted exactly as the panel scored it — no edits
after scoring.

## Why this line

One clear idea (the owner blames the battery, the phone blames the owner),
a true phone voice (unlocks, battery death by lunch), an earned surprise
(the flip from "battery problem" to "you problem"), and short enough to
repeat to a friend the same day.
