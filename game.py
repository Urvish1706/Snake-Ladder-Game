
import random
import os
import time

# Snakes and Ladders
snakes = {
    99: 54,
    70: 55,
    52: 42,
    25: 2,
    95: 72,
    89: 68
}

ladders = {
    6: 25,
    11: 40,
    17: 69,
    46: 90,
    60: 85,
    63: 81
}

player1 = 0
player2 = 0

def display_board():
    print("\n========== SNAKE & LADDER ==========\n")

    for row in range(9, -1, -1):
        numbers = list(range(row * 10 + 1, row * 10 + 11))

        if row % 2 != 0:
            numbers.reverse()

        for num in numbers:
            if num == player1 and num == player2:
                print("[P1P2]", end=" ")
            elif num == player1:
                print("[P1]", end="  ")
            elif num == player2:
                print("[P2]", end="  ")
            else:
                print(f"{num:3}", end="   ")

        print()

    print("\n====================================")

def move_player(position, player):
    dice = random.randint(1, 6)

    print(f"\n{player} rolled: {dice}")

    if position + dice > 100:
        print("Need exact number to reach 100!")
        return position

    position += dice
    print(f"{player} moved to: {position}")

    if position in snakes:
        print("Oh No! Snake bite!")
        position = snakes[position]
        print(f"Moved down to: {position}")

    elif position in ladders:
        print("Great! Ladder found!")
        position = ladders[position]
        print(f"Climbed up to: {position}")

    return position


print("\n🐍 WELCOME TO SNAKE & LADDER 🪜")

while True:

    input("\nPlayer 1 - Press Enter to roll dice...")
    player1 = move_player(player1, "Player 1")
    display_board()

    if player1 == 100:
        print("\n🏆 PLAYER 1 WINS!")
        break

    input("\nPlayer 2 - Press Enter to roll dice...")
    player2 = move_player(player2, "Player 2")
    display_board()

    if player2 == 100:
        print("\n🏆 PLAYER 2 WINS!")
        break

print("\n🎉 GAME OVER 🎉")
