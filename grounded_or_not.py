"""Deterministic sentence-to-policy overlap checker."""
import argparse
import re
from pathlib import Path

STOP_WORDS = set("a an the is are was were be been being to of for and or in on at by with from it its this that can may will must your you we our".split())
TOKEN = re.compile(r"\d+(?:\.\d+)?|[a-z]+", re.IGNORECASE)


def tokens(text):
    """Keep words and numbers, excluding common filler words."""
    return {word.lower() for word in TOKEN.findall(text)} - STOP_WORDS


def sentences(answer):
    """Split on sentence punctuation or newlines, preserving decimal numbers."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+|\n+", answer.strip())
            if part.strip()]


def check_claim(claim, lines):
    claim_tokens = tokens(claim)
    best_line = None
    overlap = set()
    for number, line in enumerate(lines, 1):
        shared = claim_tokens & tokens(line)
        if len(shared) > len(overlap):
            best_line = (number, line)
            overlap = shared
    if not overlap:
        verdict = "not supported"
    elif overlap == claim_tokens:
        verdict = "supported"
    else:
        verdict = "partly supported"
    return verdict, best_line


def main():
    parser = argparse.ArgumentParser(description="Check answer claims against a policy text file.")
    parser.add_argument("reference", type=Path, help="UTF-8 policy text file")
    parser.add_argument("answer", type=Path, help="UTF-8 answer text file")
    args = parser.parse_args()
    try:
        lines = args.reference.read_text(encoding="utf-8-sig").splitlines()
        answer = args.answer.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    for claim in sentences(answer):
        verdict, evidence = check_claim(claim, lines)
        print(f"{verdict}: {claim}")
        if evidence:
            print(f"  Line {evidence[0]}: {evidence[1]}")
        else:
            print("  Evidence: no overlapping policy line")


if __name__ == "__main__":
    main()

