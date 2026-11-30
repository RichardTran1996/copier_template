import re


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def shout(text: str) -> str:
    return text.upper() + "!"

def sum_numbers(a: int, b: int) -> int:
    return a + b