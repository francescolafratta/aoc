"""
Defines a function to get puzzle input and save it as a text file.
"""

from pathlib import Path

import os

import requests
from dotenv import load_dotenv

def check_and_write(year: int, day: int):
    DAY_DIR = Path(__file__).resolve().parent
    input_path = DAY_DIR / str(year) /f"day-{day:02d}" /"input.txt"

    if not input_path.exists():
        content = save_input(year = year, day = day)
        input_path.write_text(content, encoding="utf-8")


def save_input(year: int, day: int) -> None:
    url = "https://adventofcode.com/" + str(year) + "/day/" + str(day) + "/input"
    load_dotenv()
    cookies = {"session": os.getenv("session")}
    result = requests.get(url, cookies=cookies)
    return result.text
