#!/usr/bin/env python3
"""Check the learning ledgers before committing them. Prints every bad line; exit code 1 if there is one.

  check-ledger.py [folder]     folder defaults to ~/.agents/si/learning
"""
import json, re, sys
from pathlib import Path

NEEDED = {
    "reels": ("id", "date", "project", "kind", "cause", "source"),
    "builds": ("id", "date", "project", "what", "cause", "source"),
}


def problems(kind, d):
    for k in NEEDED[kind]:
        if not d.get(k):
            yield f"no {k}"
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", str(d.get("date"))):
        yield f"date is {d.get('date')!r}, not YYYY-MM-DD"
    a, r = d.get("accepted"), d.get("rounds_to_yes")
    if a not in ("yes", "no", "pending"):
        yield f'accepted is {a!r}: use "yes", "no" or "pending" (put nuance in accepted_note)'
    if "rounds_to_yes" not in d:
        yield "no rounds_to_yes (null until the owner says yes)"
    elif r is not None and (type(r) is not int or r < 1):
        yield f"rounds_to_yes is {r!r}: null until a yes, then 1 or more"
    elif r is not None and a != "yes":
        yield f"rounds_to_yes is {r} but accepted is {a!r}"
    if "first_reaction" not in d:
        yield "no first_reaction (null while the owner hasn't seen it)"
    if kind == "builds" and not isinstance(d.get("bugs_after_merge"), list):
        yield "bugs_after_merge must be a list, empty at first"


def main():
    root = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else Path.home() / ".agents/si/learning"
    bad = 0
    for kind in NEEDED:
        seen = set()
        for n, line in enumerate((root / kind / "ledger.jsonl").read_text().splitlines(), 1):
            if not line.strip():
                continue
            try:
                d = json.loads(line)
            except ValueError as e:
                found, name = [f"not valid JSON: {e}"], "?"
            else:
                name = d.get("id")
                found = list(problems(kind, d)) + (["id is used twice"] if name in seen else [])
                seen.add(name)
            for f in found:
                bad += 1
                print(f"{kind}/ledger.jsonl:{n} {name}: {f}")
    print(f"{bad} problem(s)" if bad else "ledgers ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
