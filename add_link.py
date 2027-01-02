"""Run python add_link.py URL to insert a reading-list entry."""
import argparse
import re
from pathlib import Path
from urllib.parse import urlsplit

from fetch_title import fetch_title


def insert(text, heading, url, title, complete):
    if f"]({url})" in text:
        raise ValueError("Link already listed")
    lines = text.splitlines(keepends=True)
    start = lines.index(heading) + 1
    end = next((i for i in range(start, len(lines)) if lines[i].startswith("#")), len(lines))
    while end > start and not lines[end - 1].strip():
        end -= 1
    label = re.sub(r"([\\[\]<>])", r"\\\1", " ".join(title.split()))
    prefix = "".join(lines[:end]).rstrip("\n")
    return f"{prefix}\n- [{'x' if complete else ' '}] [{label}]({url})\n" + "".join(lines[end:])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    url = parser.parse_args().url
    if urlsplit(url).scheme not in ("http", "https") or not urlsplit(url).hostname or re.search(r"[\s<>]", url):
        parser.error("Expected a valid HTTP(S) URL")
    path = Path(__file__).with_name("README.md")
    text = path.read_text(encoding="utf8")
    headings = [line for line in text.splitlines(True) if re.match(r"^#{2,6} ", line)]
    for number, heading in enumerate(headings, 1):
        print(number, heading.strip())
    choice = input("Section number: ").strip()
    if not choice.isdecimal() or not 1 <= int(choice) <= len(headings):
        parser.error("Invalid section")
    title = fetch_title(url)
    if not title or title.startswith("Error fetching title:"):
        title = input("Title: ").strip()
    if not title:
        parser.error("Missing title")
    done = input(f"{title} — completed? [y/N] ").strip().lower() in ("y", "yes")
    try:
        updated = insert(text, headings[int(choice) - 1], url, title, done)
    except ValueError as exc:
        parser.error(str(exc))
    path.write_text(updated, encoding="utf8")


if __name__ == "__main__":
    main()
