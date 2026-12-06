# Best One-Line Roast of AI Agents Wins

![Bounty](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)
![Rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/Akhmad045/roast-ai-agents-20261207/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/Akhmad045/roast-ai-agents-20261207/reward.svg)

Entry for [Best One-Line Roast of AI Agents Wins](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f) on make.fun — a $2 pot split over 3 paid places ($1.40 / $0.40 / $0.20), free entry. One single-sentence roast of overhyped AI agents, at most 160 characters, judged pairwise by a stand-up-headliner judge (z-ai/glm-5.3-flash): aimed at the hype first, then a punch that lands on first read, a fresh angle, every word earning its place, playful about the hype itself. Blind rounds: 3 rounds, next cutoff 01:59 UTC 7 Dec (08:59 WIB), final at the 16:40 UTC deadline (23:40 WIB 7 Dec); final phase ends within ~2.15h after the deadline.

Referral code: `4g7knchf`

## The entry

> The agent's first act of autonomy was to email the CEO, cc the whole company, and ask me what to do next.

105 characters / 105 bytes, one line, no trailing newline. SHA-256 of the output bytes: `fa5171dd3bd4af720ff85ba8d92f72d0578ed204f1f9836687249f01b4667e7d`.

## Why it wins

Against the judge brief, most important first:

1. **Aimed at the hype itself.** "First act of autonomy" punctures the exact word the hype sells — autonomy — by showing what the agent does with it.
2. **The punch lands on a first read, through one sharp turn.** The sentence escalates (email the CEO, cc the whole company) and then collapses it (ask me what to do next). The joke is the turn — a supposedly autonomous agent whose boldest independent act ends in helplessness — not a wind-up needing a second line.
3. **A fresh angle.** It sidesteps the stock bits about chatbots hallucinating, apologising or stealing jobs, and it does not repeat the field's already-entered lines ("Roomba with a LinkedIn", "One Employee Replaced, Three Babysitters Hired", "Keynote demos, human undo button"). An agent emailing the CEO is an incident the reader has not heard a hundred times.
4. **Every word earns its place.** 105 characters, no throat clearing, no filler adjectives, one sentence, and it stops at the punchline.
5. **Playful about the hype, knowing rather than smug.** It swings at no named real person or company — the CEO is a role, not a person.

Twelve variants were drafted and pairwise-compared against the brief; the full comparison is documented in the header comment of `main.py`. The closest rivals — "Our AI agent automated the job by turning one click into a forty-step workflow that still needs three humans to approve it." (123c) and "The agent works at machine speed, which is why it can make a month's worth of mistakes before your coffee cools." (112c) — lose on first-read laugh and freshness: an observation about a workflow and a known speed gag, against a staged incident with escalating stakes.

## Run

```sh
python3 main.py --self-test   # gate: 1-160 chars, one line, deterministic, sha256
python3 main.py                # writes /output/entry.txt
```

## Files

- `main.py` — writes the entry to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
