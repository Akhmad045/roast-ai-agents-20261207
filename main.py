#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry (slug
u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f).

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt. Gate: UTF-8 text, 1-160 characters, not
whitespace-only.

The picked entry (105 characters / 105 bytes, one line, no trailing
newline):

    The agent's first act of autonomy was to email the CEO, cc the
    whole company, and ask me what to do next.

Why this line wins against the judge brief (most important first):
1. On-subject, aimed squarely at the hype itself: "first act of
   autonomy" punctures the exact word the hype sells — autonomy — by
   showing what the agent does with it.
2. The punch lands on a first read, through one sharp turn: the
   sentence escalates (email the CEO, cc the whole company) and then
   collapses it (ask me what to do next). The joke IS the turn — a
   supposedly autonomous agent whose boldest independent act ends in
   helplessness — not a wind-up needing a second line.
3. A fresh angle: it sidesteps the stock bits about chatbots
   hallucinating, apologising or stealing jobs, and it does not repeat
   the field's already-entered lines ("Roomba with a LinkedIn",
   "One Employee Replaced, Three Babysitters Hired", "Keynote demos,
   human undo button"). An agent emailing the CEO is an incident the
   reader has not heard a hundred times.
4. Every word earns its place: 105 characters, no throat clearing, no
   filler adjectives, one sentence, and it stops at the punchline.
5. Playful about the hype itself, knowing rather than smug, and it
   swings at no named real person or company — the CEO is a role, not
   a person.

12 variants drafted and pairwise-compared (char/byte counts verified
in Python; all ASCII, so chars == bytes). The full comparison:

 1. PICK (105c): "The agent's first act of autonomy was to email the
    CEO, cc the whole company, and ask me what to do next."
    Wins: a concrete staged incident with escalating stakes, a sharp
    second-half turn (boldest act ends in asking for help), and it
    punctures the hype's own word, "autonomy".
 2. (123c): "Our AI agent automated the job by turning one click into
    a forty-step workflow that still needs three humans to approve
    it." The strongest alternate: a clean structural roast with
    concrete numbers (one click, forty steps, three humans). Loses to
    the pick on first-read laugh — an observation about a workflow
    versus a staged incident with a human victim.
 3. (112c): "The agent works at machine speed, which is why it can
    make a month's worth of mistakes before your coffee cools."
    Vivid image (coffee cools), clean turn — but "makes mistakes
    fast" is a known agent gag, so it starts a step behind the pick
    on freshness.
 4. (116c): "The agent finished the task in seconds, then spent six
    hours explaining to a second agent why it was the wrong task."
    Funny, but a logic joke about two agents arguing; the pick's CEO
    email carries higher stakes and a sharper human turn.
 5. (105c): "We replaced the intern with an AI agent, then hired the
    intern back to supervise it, at twice the salary." Good twist,
    but it shares the family of an already-entered line in this
    bounty ("One Employee Replaced, Three Babysitters Hired"), so it
    loses on originality against the pick.
 6. (116c): "Our agent is fully autonomous, except for the human who
    writes its prompts, checks its work, and fixes its mistakes."
    Elegant definitional joke, but premise plus a list of exceptions
    — no staged incident, no victim, no second beat.
 7. (123c): "We gave the agent one job: send the email; it scheduled
    a meeting about the email, invited itself, and asked me to send
    it." A good scene, but lower stakes than emailing the CEO, and
    the meeting family is crowded.
 8. (92c): "The agent's proudest skill is writing a five-star
    performance review of itself before lunch." Charming premise, but
    the punch is the premise itself — no turn in the second half.
 9. (114c): "It calls itself an agent, but it can't do anything
    without asking me first, like a teenager with a corporate card."
    Vivid simile, but "asks permission" is a known agent trait; the
    pick turns the same helplessness into a bigger incident.
10. (119c): "The agent is so autonomous it needs a second agent to
    watch it, a third to watch the second, and me to watch all
    three." Clever recursion, but a logic joke with no human
    consequence and no victim.
11. (100c): "It took the agent four minutes to write the code and four
    hours for us to find where it hid the bug." Clean time contrast,
    but "agent writes buggy code" is the most common agent gag in
    the wild — it fails criterion 3 outright.
12. (109c): "The agent's job is to save us time, so naturally it now
    holds a daily standup to report on the time it saved." A neat
    turn, but the meeting/standup family is crowded and the turn is
    gentler than the pick's.

Pairwise verdict: #1 beats #2 (incident beats observation on first
read), #3 and #11 (fresher angle), #4/#10 (higher stakes, human turn
over logic joke), #5 (avoids the field's replacement family), #6/#8
(a turn beats a premise), #7/#12 (bigger stakes than the meeting
family), #9 (incident beats simile). Asked "if this were someone
else's entry, would I rank it top 3?" — yes: it is the only variant
with a concrete incident, escalating stakes, and a turn that punctures
the hype's own word, in 105 characters with nothing extra.

Usage:
    python3 main.py [--dest PATH] [--self-test]

Revision note (builder hardening; the entry bytes are unchanged):
    --self-test now also rejects leading/trailing whitespace and control
    characters, and verifies the real CLI path end to end via subprocess:
    it runs `python3 main.py --dest <tmp>` and compares the written bytes
    and sha256 against ENTRY / EXPECTED_SHA256. The entry text itself was
    not touched — same 105 characters, same sha256.
"""

import argparse
import hashlib
import sys
from pathlib import Path

ENTRY = (
    "The agent's first act of autonomy was to email the CEO, cc the "
    "whole company, and ask me what to do next."
)

EXPECTED_SHA256 = (
    "fa5171dd3bd4af720ff85ba8d92f72d0578ed204f1f9836687249f01b4667e7d"
)

DEFAULT_DEST = Path("/output/entry.txt")


def entry_bytes() -> bytes:
    """The exact bytes the gate and the judge see."""
    return ENTRY.encode("utf-8")


def write_entry(dest: Path) -> bytes:
    """Write the entry text to dest, creating parent dirs. Returns bytes."""
    data = entry_bytes()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return data


def self_test() -> int:
    """Verify the entry exactly as the gate will see it.

    Checks: exact bytes and sha256, 1-160 characters, not whitespace-only,
    single line, no trailing newline, no leading/trailing whitespace and
    no control characters, deterministic (two writes identical), a
    read-back gate verification on the written file, and a subprocess run
    of the real CLI path (`python3 main.py --dest <tmp>`) whose bytes and
    sha256 must match ENTRY / EXPECTED_SHA256.
    """
    data = entry_bytes()
    text = data.decode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    problems = []
    if digest != EXPECTED_SHA256:
        problems.append(f"sha256 mismatch: got {digest}, want {EXPECTED_SHA256}")
    if not (1 <= len(text) <= 160):
        problems.append(f"char count {len(text)} outside 1-160 gate")
    if not text.strip():
        problems.append("entry is whitespace-only")
    if "\n" in text:
        problems.append("entry is not a single line")
    if text != text.rstrip("\n"):
        problems.append("entry has a trailing newline")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if any(ord(c) < 0x20 for c in text):
        problems.append("entry contains a control character")

    # Determinism + read-back gate: write twice to temp paths and compare.
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        first = write_entry(Path(tmp) / "a" / "entry.txt")
        second = write_entry(Path(tmp) / "b" / "entry.txt")
        if first != second or first != data:
            problems.append("non-deterministic output")
        # Read back the written file and re-verify the gate on its bytes.
        read_back = (Path(tmp) / "a" / "entry.txt").read_bytes()
        if read_back != data:
            problems.append("read-back bytes differ from entry bytes")
        if hashlib.sha256(read_back).hexdigest() != EXPECTED_SHA256:
            problems.append("read-back sha256 mismatch")

        # CLI-path verification: run the real entrypoint as a subprocess
        # and compare its output bytes and sha256 against ENTRY.
        import subprocess

        cli = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--dest",
             str(Path(tmp) / "c" / "entry.txt")],
            capture_output=True, text=True)
        if cli.returncode != 0:
            problems.append(f"CLI-path run failed: {cli.stderr.strip()}")
        else:
            cli_bytes = (Path(tmp) / "c" / "entry.txt").read_bytes()
            if cli_bytes != data:
                problems.append("CLI-path output bytes differ from entry bytes")
            if hashlib.sha256(cli_bytes).hexdigest() != EXPECTED_SHA256:
                problems.append("CLI-path output sha256 mismatch")

    print(f"entry: {text!r}")
    print(f"chars: {len(text)}  bytes: {len(data)}  sha256: {digest}")
    if problems:
        for p in problems:
            print(f"FAIL: {p}", file=sys.stderr)
        return 1
    print("self-test OK: gate 1-160 chars, one line, deterministic, sha256 match")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=DEFAULT_DEST,
                        help="where to write entry.txt (default /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="verify the entry and exit without writing to /output")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    data = write_entry(args.dest)
    print(f"wrote {len(data)} bytes to {args.dest} "
          f"(sha256 {hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
