import random
import json
import os
from datetime import datetime

FILE_NAME = "players.json"

# ---------------------------
# Database Functions
# ---------------------------

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# ---------------------------
# Achievement System
# ---------------------------

def get_achievement(wins):
    if wins >= 100:
        return "🏆 Legend"
    elif wins >= 50:
        return "🥇 Champion"
    elif wins >= 20:
        return "🥈 Warrior"
    elif wins >= 10:
        return "🥉 Challenger"
    else:
        return "🎮 Beginner"

# ---------------------------
# Winner Logic
# ---------------------------

def check_winner(player, computer):

    if player == computer:
        return "Draw"

    if (
        (player == "s" and computer == "w") or
        (player == "w" and computer == "g") or
        (player == "g" and computer == "s")
    ):
        return "Win"

    return "Lose"

# ---------------------------
# AI Logic
# ---------------------------

def medium_ai(history):

    if len(history) < 3:
        return random.choice(["s", "w", "g"])

    most_common = max(set(history), key=history.count)

    counter = {
        "s": "g",
        "w": "s",
        "g": "w"
    }

    return counter[most_common]

# ---------------------------
# Main Game
# ---------------------------

data = load_data()

print("=" * 40)
print("🐍 SNAKE WATER GUN PRO")
print("=" * 40)

name = input("Enter your name: ").title()

if name not in data:
    data[name] = {
        "wins": 0,
        "losses": 0,
        "draws": 0,
        "matches": 0
    }

while True:

    print("\nDifficulty Levels")
    print("1. Easy")
    print("2. Medium")

    difficulty = input("Choose difficulty (1/2): ")

    while True:
        try:
            rounds = int(input("Number of rounds: "))
            if rounds > 0:
                break
            else:
                print("Enter positive number!")
        except ValueError:
            print("Invalid input!")

    player_score = 0
    computer_score = 0
    player_history = []
    match_history = []

    choices = {
        "s": "Snake",
        "w": "Water",
        "g": "Gun"
    }

    for round_num in range(1, rounds + 1):

        print(f"\n----- Round {round_num} -----")

        while True:
            player = input(
                "Choose Snake(s), Water(w), Gun(g): "
            ).lower()

            if player in choices:
                break

            print("Invalid Choice!")

        player_history.append(player)

        if difficulty == "2":
            computer = medium_ai(player_history)
        else:
            computer = random.choice(["s", "w", "g"])

        result = check_winner(player, computer)

        print(f"You      : {choices[player]}")
        print(f"Computer : {choices[computer]}")

        if result == "Win":
            print("✅ You Win!")
            player_score += 1

        elif result == "Lose":
            print("❌ You Lose!")
            computer_score += 1

        else:
            print("🤝 Draw!")

        match_history.append({
            "round": round_num,
            "player": choices[player],
            "computer": choices[computer],
            "result": result
        })

    print("\n" + "=" * 40)
    print("FINAL RESULT")
    print("=" * 40)

    print(f"Your Score     : {player_score}")
    print(f"Computer Score : {computer_score}")

    if player_score > computer_score:
        print("🏆 MATCH WON")
        data[name]["wins"] += 1

    elif player_score < computer_score:
        print("💻 COMPUTER WON")
        data[name]["losses"] += 1

    else:
        print("🤝 MATCH DRAW")
        data[name]["draws"] += 1

    data[name]["matches"] += 1

    total = (
        data[name]["wins"] +
        data[name]["losses"] +
        data[name]["draws"]
    )

    win_rate = (data[name]["wins"] / total) * 100

    print("\nPLAYER STATISTICS")
    print("-" * 40)

    print("Matches :", data[name]["matches"])
    print("Wins    :", data[name]["wins"])
    print("Losses  :", data[name]["losses"])
    print("Draws   :", data[name]["draws"])

    print(f"Win Rate: {win_rate:.2f}%")

    achievement = get_achievement(
        data[name]["wins"]
    )

    print("Achievement:", achievement)

    print("\nMATCH HISTORY")
    print("-" * 40)

    for match in match_history:
        print(
            f"Round {match['round']} | "
            f"You: {match['player']} | "
            f"Computer: {match['computer']} | "
            f"{match['result']}"
        )

    save_data(data)

    print("\nData Saved Successfully!")
    print(
        "Date:",
        datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    again = input(
        "\nPlay Again? (y/n): "
    ).lower()

    if again != "y":
        print("\nThanks for Playing!")
        break