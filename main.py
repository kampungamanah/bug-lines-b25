#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Produces one subject line for a bug report whose reporter is obviously
the person at fault, and writes it to /output/entry.txt.

Craft notes (from the published judge brief):
  - the line must read as a software bug-report subject line;
  - the laugh must land for an ordinary reader, from the situation
    itself rather than from a tech in-joke;
  - the reporter's own blunder must be unmistakable from the line alone;
  - it must read in one breath, with the turn arriving on the last
    few words;
  - the details must be concrete and fresh, a specific silly mistake.

The chosen line is built as an escalating confession: it opens by
blaming the calendar, stacks three increasingly disastrous guests
(boss, ex, 200 coworkers), names the one appointment nobody wants
an audience for, confesses the exact tap that caused it, and lands
its twist on the final three words: "for moral support".
"""

from __future__ import annotations

import os
import sys

# ---------------------------------------------------------------------------
# Draft candidates. Each was written to the same brief and then scored
# against the judge's five criteria. The strongest is selected below;
# the rest stay here as the record of the drafting pass.
# ---------------------------------------------------------------------------

CANDIDATES = [
    # Escalating guest list, exact confession, motive twist at the end.
    "Calendar invited my boss, my ex, and 200 coworkers to my colonoscopy after I tapped 'share with everyone' for moral support",
    # Escalating list of absurd unlockers, confession on the last words.
    "Bug: phone unlocks for my twin, my cat, and a photo of me asleep — I registered all three faces as mine",
    # A scheduled act of cowardice that fired on time.
    "App sent 'I quit' to my boss at midnight because I scheduled my drafts to auto-send if I chickened out",
    # Two deletions, then blame aimed at the cloud.
    "Cloud lost both my files after I deleted the original and the only backup to 'free up space'",
    # One filename, two documents, the wrong one in the tray.
    "Printer prints my diary instead of invoices since I renamed both files 'final-final-USE-THIS-ONE'",
    # A password chosen so it could never be forgotten, now rejected.
    "Login says my password is wrong since I changed it to 'wrong' so I would never forget it",
    # A price test nobody was supposed to pass.
    "Website charged everyone 0.00 for 6 hours after I set the price to 'free' to test if anyone was watching",
]

# The winner: it blames the calendar in the first two words, confesses
# the reporter's own tap in the middle, escalates boss -> ex -> 200
# coworkers, and saves the motive ("for moral support") for the final
# three words, so the turn arrives exactly where a subject line ends.
ENTRY = CANDIDATES[0]

# The gate from the sealed scorer: UTF-8 text, 1..200 characters,
# not only white space. One subject line means exactly one line.
MIN_CHARS = 1
MAX_CHARS = 200

# Markers that make the reporter's own fault unmistakable in the line.
CONFESSION_MARKERS = ("I tapped", "I registered", "I scheduled", "I deleted", "I renamed", "I changed", "I set")

# The twist must sit on the last few words, so the chosen line has to
# end with its motive rather than explaining itself afterwards.
EXPECTED_ENDING = "for moral support"


def check_candidate(text: str) -> list[str]:
    """Return a list of problems with one candidate line (empty = clean)."""
    problems: list[str] = []

    if not isinstance(text, str):
        return ["candidate is not text"]

    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(f"length {len(text)} outside {MIN_CHARS}..{MAX_CHARS} characters")

    if not text.strip():
        problems.append("candidate is only white space")

    if "\n" in text or "\r" in text:
        problems.append("candidate is not a single line")

    if text != text.strip():
        problems.append("candidate has leading or trailing white space")

    # Stricter form guard: no control characters, zero-width marks,
    # or doubled spaces that would render as gaps in a ticket list.
    if any(ord(ch) < 32 or ord(ch) == 127 or ord(ch) in (0x200B, 0x200C, 0x200D, 0xFEFF) for ch in text):
        problems.append("candidate contains control or zero-width characters")
    if "  " in text:
        problems.append("candidate contains doubled spaces")

    if not any(marker in text for marker in CONFESSION_MARKERS):
        problems.append("candidate never confesses the reporter's own action")

    # A subject line reads in one breath: keep it under 30 words.
    if len(text.split()) > 30:
        problems.append(f"candidate runs to {len(text.split())} words; too long for one breath")

    # Concrete specifics: a digit, a number word, or quoted exact wording.
    number_words = ("one", "two", "three", "both", "midnight")
    lowered = text.lower()
    has_number = any(ch.isdigit() for ch in text) or any(
        f" {word} " in f" {lowered} " or lowered.startswith(word) for word in number_words
    )
    if not has_number and "'" not in text:
        problems.append("candidate has no concrete number or quoted wording")

    # The joke must be self-contained: no trailing explanation.
    if text.endswith("...") or text.lower().endswith("lol"):
        problems.append("candidate leans on a trailing gag instead of the situation")

    return problems


def check_entry(text: str) -> list[str]:
    """Run the full gate, plus the checks specific to the chosen line."""
    problems = check_candidate(text)

    if not text.endswith(EXPECTED_ENDING):
        problems.append(f"chosen line must end on its twist: {EXPECTED_ENDING!r}")

    # The escalation must be present and in order: boss, then ex, then
    # the crowd. Each step raises the stakes of the same invitation.
    escalation = ("my boss", "my ex", "200 coworkers")
    positions = [text.find(step) for step in escalation]
    if any(pos < 0 for pos in positions):
        problems.append("chosen line is missing a step of the guest-list escalation")
    elif positions != sorted(positions):
        problems.append("guest-list escalation is out of order")

    if "colonoscopy" not in text:
        problems.append("chosen line lost the appointment nobody wants an audience for")

    if "'share with everyone'" not in text:
        problems.append("chosen line lost the exact tap that caused the bug")

    return problems


def output_path() -> str:
    """Where the harness expects the entry, with a local fallback."""
    harness_dir = "/output"
    try:
        os.makedirs(harness_dir, exist_ok=True)
        probe = os.path.join(harness_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join(harness_dir, "entry.txt")
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main() -> int:
    print("Self-Incriminating Bug Lines — candidate check")
    print("=" * 60)

    failures = 0
    for index, candidate in enumerate(CANDIDATES, start=1):
        problems = check_candidate(candidate)
        status = "OK  " if not problems else "FAIL"
        print(f"[{status}] candidate {index}: {len(candidate)} chars, {len(candidate.split())} words")
        print(f"       {candidate}")
        for problem in problems:
            print(f"       - {problem}")
            failures += 1

    print("-" * 60)
    entry_problems = check_entry(ENTRY)
    if entry_problems:
        print("[FAIL] chosen entry does not pass its own gate:")
        for problem in entry_problems:
            print(f"       - {problem}")
        return 1

    print(f"[OK  ] chosen entry: {len(ENTRY)} chars, {len(ENTRY.split())} words")
    print(f"       {ENTRY}")

    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    # Read it back as raw bytes and verify the exact byte sequence,
    # so encoding surprises (BOM, CRLF, truncation) cannot slip past.
    with open(path, "rb") as handle:
        raw = handle.read()

    expected_raw = (ENTRY + "\n").encode("utf-8")
    if raw != expected_raw:
        print(f"[FAIL] byte read-back mismatch: expected {len(expected_raw)} bytes, got {len(raw)}")
        return 1
    if raw.startswith(b"\xef\xbb\xbf"):
        print("[FAIL] written entry carries a UTF-8 BOM")
        return 1
    if b"\r" in raw:
        print("[FAIL] written entry contains CR bytes; expected LF only")
        return 1

    written = raw.decode("utf-8")
    written_line = written.rstrip("\n")
    if written_line != ENTRY:
        print(f"[FAIL] read-back mismatch: wrote {ENTRY!r}, read {written_line!r}")
        return 1

    if not (MIN_CHARS <= len(written_line) <= MAX_CHARS) or not written_line.strip():
        print("[FAIL] written entry is outside the sealed gate (1..200 chars, non-blank)")
        return 1

    print(f"[OK  ] wrote {path} ({len(raw)} bytes, UTF-8, LF only, no BOM)")
    print("[OK  ] byte read-back matches the chosen entry exactly; gate 1..200 chars satisfied")
    print("=" * 60)
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
