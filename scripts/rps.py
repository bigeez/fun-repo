#!/usr/bin/env python3
"""Rock, Paper, Scissors."""
import random

choices = ["rock", "paper", "scissors"]
score = {"you": 0, "cpu": 0}
print("Rock, Paper, Scissors! Type quit to exit.\n")

while True:
    user = input("Your move (rock/paper/scissors): ").strip().lower()
    if user == "quit":
        print(f"\nFinal score - You: {score['you']} | CPU: {score['cpu']}")
        break
    if user not in choices:
        print("Invalid choice!")
        continue
    cpu = random.choice(choices)
    print(f"CPU chose: {cpu}")
    if user == cpu:
        print("Tie!")
    elif (user == "rock" and cpu == "scissors") or \
         (user == "paper" and cpu == "rock") or \
         (user == "scissors" and cpu == "paper"):
        print("You win!")
        score["you"] += 1
    else:
        print("CPU wins!")
        score["cpu"] += 1
