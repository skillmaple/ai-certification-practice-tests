"""Take a SkillMaple practice test in the terminal.

    python quiz.py --list
    python quiz.py github-copilot-gh-300
    python quiz.py github-copilot-gh-300 --shuffle --limit 10

Type the letter of your answer and press Enter. Press Enter alone to skip.
Uses only the Python standard library.
"""
import argparse
import json
import random
import sys
from pathlib import Path

EXAMS = Path(__file__).parent / "exams"


def slugs():
    """The exams in the exams folder, by file name."""
    return sorted(p.stem for p in EXAMS.glob("*.json"))


def load(slug):
    """Read one exam. Stops with the list of exams if the name is not one of them."""
    path = EXAMS / (slug + ".json")
    if slug not in slugs():
        sys.exit("No exam called '" + slug + "'. Choose one of: " + ", ".join(slugs()))
    return json.loads(path.read_text(encoding="utf-8"))


def parse_answer(text, options):
    """Turn 'b' or ' B ' into 1. Anything that is not one letter in range gives None."""
    text = text.strip().upper()
    if len(text) != 1 or not "A" <= text <= "Z":
        return None
    index = ord(text) - ord("A")
    return index if index < options else None


def score(questions, picked):
    """Count answered and correct, overall and for each domain. picked maps question id to option index."""
    domains = {}
    answered = correct = 0
    for q in questions:
        d = domains.setdefault(q["domain"], {"name": q["domain"], "answered": 0, "correct": 0, "total": 0})
        d["total"] += 1
        if q["id"] in picked:
            answered += 1
            d["answered"] += 1
            if picked[q["id"]] == q["answer"]:
                correct += 1
                d["correct"] += 1
    return {"answered": answered, "correct": correct, "total": len(questions), "domains": list(domains.values())}


def pick(exam, limit=0, shuffle=False, seed=None):
    """A copy of the exam with its questions shuffled and cut to the limit. 0 means all of them."""
    questions = list(exam["questions"])
    if shuffle:
        random.Random(seed).shuffle(questions)
    if limit > 0:
        questions = questions[:limit]
    return {**exam, "questions": questions}


def run(exam, read=input, out=sys.stdout):
    """Ask every question, then print the score and explain each question that was missed or skipped."""
    questions = exam["questions"]
    picked = {}
    say = lambda text="": print(text, file=out)
    say(exam["exam"]["name"] + ": " + str(len(questions)) + " questions. Enter alone skips a question.")
    ended = False
    for number, q in enumerate(questions, 1):
        if ended:
            break
        say()
        say(str(number) + ". " + q["question"])
        for i, option in enumerate(q["options"]):
            say("   " + chr(65 + i) + ". " + option)
        last = chr(64 + len(q["options"]))
        while True:
            out.write("Your answer: ")
            out.flush()
            try:
                typed = read()
            except EOFError:
                typed = ""
                ended = True
            if typed == "":  # input has run out (a file or pipe ended), so stop asking
                ended = True
                break
            if not typed.strip():
                break
            choice = parse_answer(typed, len(q["options"]))
            if choice is not None:
                picked[q["id"]] = choice
                break
            say("Type a letter from A to " + last + ", or press Enter to skip.")

    result = score(questions, picked)
    say()
    say("Score: " + str(result["correct"]) + " of " + str(result["total"]) + " correct (" + str(result["answered"]) + " answered).")
    for d in result["domains"]:
        say("  " + d["name"] + ": " + str(d["correct"]) + " of " + str(d["total"]))
    missed = [q for q in questions if picked.get(q["id"]) != q["answer"]]
    if missed:
        say()
        say("Questions to review:")
    for q in missed:
        say()
        say(q["question"])
        if q["id"] in picked:
            say("  You chose " + chr(65 + picked[q["id"]]) + ". " + q["options"][picked[q["id"]]])
        else:
            say("  You skipped this one.")
        say("  Answer: " + chr(65 + q["answer"]) + ". " + q["options"][q["answer"]])
        say("  " + q["explanation"])
        for source in q.get("sources", []):
            say("  Read more: " + source["url"])
    return result


def ask():
    """input() that keeps a blank line distinct from the end of input: a blank line comes back as a newline."""
    return input() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Take a SkillMaple practice test in the terminal.")
    parser.add_argument("exam", nargs="?", help="the exam to take; see --list")
    parser.add_argument("--list", action="store_true", help="show the exams and stop")
    parser.add_argument("--shuffle", action="store_true", help="ask the questions in a random order")
    parser.add_argument("--limit", type=int, default=0, help="ask only this many questions")
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):  # some Windows consoles cannot print every character; show "?" instead of failing
        sys.stdout.reconfigure(errors="replace")
    if args.list or not args.exam:
        for slug in slugs():
            exam = load(slug)
            print(slug + "  (" + exam["exam"]["name"] + ", " + str(len(exam["questions"])) + " questions)")
        return
    try:
        run(pick(load(args.exam), limit=args.limit, shuffle=args.shuffle), read=ask)
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
