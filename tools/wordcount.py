"""Word-count the Strategy writeup body against the 2,000-word cap.

The Kaggle Writeup counts the body only; title/subtitle and our local front matter
are not part of it. Tables are reported separately because they carry evidence
rather than argument -- keep prose under the cap and push data into tables/figures.

Usage: python tools/wordcount.py [path]        (default: docs/strategy-report-submission.md)
"""
import re
import sys

CAP = 2000
# Local scaffolding that is not part of the submitted body.
SKIP = ("Title", "Subtitle", "Attachments", "Figure list", "Figures", "Local notes")


def words(lines):
    return len(re.findall(r"[A-Za-z0-9'’-]+", "\n".join(lines)))


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "docs/strategy-report-submission.md"
    body = open(path, encoding="utf-8").read().split("\n")

    # Everything before the first "## " heading is local front matter.
    sections, name, buf = [], None, []
    for line in body:
        if line.startswith("## "):
            if name is not None:
                sections.append((name, buf))
            name, buf = line[3:].strip(), []
        elif name is not None:
            buf.append(line)
    if name is not None:
        sections.append((name, buf))

    total_prose = total_table = 0
    print(f"{'section':44} {'prose':>6} {'table':>6}")
    print("-" * 58)
    for name, buf in sections:
        if any(name.startswith(s) for s in SKIP):
            continue
        prose = [x for x in buf if not x.strip().startswith("|")]
        table = [x for x in buf if x.strip().startswith("|")]
        p, t = words(prose), words(table)
        total_prose += p
        total_table += t
        print(f"{name[:44]:44} {p:>6} {t:>6}")

    print("-" * 58)
    print(f"{'BODY PROSE':44} {total_prose:>6} {total_table:>6}")
    slack = CAP - total_prose
    verdict = f"{slack} words of slack" if slack >= 0 else f"OVER BY {-slack}"
    print(f"\ncap {CAP} -> {verdict}")
    print(f"prose + tables = {total_prose + total_table}"
          f" ({'within' if total_prose + total_table <= CAP else 'over'} cap if tables count)")
    return 0 if slack >= 0 else 1


if __name__ == "__main__":
    sys.exit(main())
