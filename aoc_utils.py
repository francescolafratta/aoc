"""
Helpers for fetching puzzle input and submitting Advent of Code answers.
"""

import os
from html.parser import HTMLParser
from pathlib import Path
from typing import Literal

import requests
from dotenv import load_dotenv


class _ArticleTextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_article = False
        self._parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "article":
            self._in_article = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "article":
            self._in_article = False

    def handle_data(self, data: str) -> None:
        if self._in_article:
            self._parts.append(data)

    @property
    def text(self) -> str:
        return " ".join(" ".join(self._parts).split())


def _session_cookie() -> str:
    load_dotenv()
    session = os.getenv("session")
    if not session:
        raise RuntimeError(
            "Missing Advent of Code session cookie in the 'session' environment variable."
        )
    return session


def check_and_write(year: int, day: int) -> None:
    day_dir = Path(__file__).resolve().parent
    input_path = day_dir / str(year) / f"day-{day:02d}" / "input.txt"

    if not input_path.exists():
        content = save_input(year=year, day=day)
        input_path.write_text(content, encoding="utf-8")


def save_input(year: int, day: int) -> str:
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    result = requests.get(url, cookies={"session": _session_cookie()}, timeout=30)
    result.raise_for_status()
    return result.text


def submit_answer(year: int, day: int, part: Literal[1, 2], answer: str | int) -> str:
    """Submit an answer and return Advent of Code's feedback message."""
    if part not in (1, 2):
        raise ValueError("part must be 1 or 2")

    url = f"https://adventofcode.com/{year}/day/{day}/answer"
    response = requests.post(
        url,
        cookies={"session": _session_cookie()},
        data={"level": part, "answer": str(answer)},
        timeout=30,
    )
    response.raise_for_status()

    parser = _ArticleTextParser()
    parser.feed(response.text)
    message = parser.text
    if not message:
        raise ValueError("Advent of Code returned no submission feedback.")
    return message
