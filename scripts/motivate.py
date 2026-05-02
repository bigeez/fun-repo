#!/usr/bin/env python3
"""Prints a motivational banner."""
import random

quotes = [
    ("Keep going.", "You are doing great."),
    ("Ship it.", "Perfect is the enemy of done."),
    ("Debug mode:", "Life is full of breakpoints."),
    ("Error 404:", "Excuses not found."),
    ("git commit -m", "'Another day, another feature'"),
]

q = random.choice(quotes)
width = max(len(q[0]), len(q[1])) + 4
line = "=" * width
print(f"\n+{line}+")
print(f"|{q[0]:^{width}}|")
print(f"|{q[1]:^{width}}|")
print(f"+{line}+\n")
