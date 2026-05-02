#!/usr/bin/env python3
"""A tiny fortune teller for developers."""
import random

fortunes = [
    "A bug-free day awaits you.",
    "Your next deploy will succeed on the first try.",
    "Someone will finally review your PR today.",
    "The tests will all pass. Eventually.",
    "You will find the missing semicolon.",
    "Coffee will taste unusually good this morning.",
    "Your rubber duck debugging session will be fruitful.",
    "You will understand the regex you wrote last month.",
    "Git will not corrupt your repository today.",
    "The documentation will actually be accurate.",
    "Your code review will have zero nitpicks.",
    "The production server will not catch fire.",
    "pip install will work without any conflicts.",
]

print("Your fortune:", random.choice(fortunes))
