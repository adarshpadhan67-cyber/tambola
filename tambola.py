import random

def play():
    n = int(input("Enter number of players: "))

    players = []

    i = 0
    while i < n:
        nums = random.sample(range(1, 91), 15)
        players.append(nums)
        print("Player", i + 1, ":", nums)
        i += 1

    pool = list(range(1, 91))
    random.shuffle(pool)

    for draw in pool:
        input("\nDraw: " + str(draw) + " (Press Enter)")

        i = 0
        while i < n:
            if draw in players[i]:
                players[i].remove(draw)

            if len(players[i]) == 0:
                while True:
                    r = input("Game Over! Reveal winner? (y/n): ")
                    if r == "y":
                        print("Winner is Player", i + 1)
                        return
                    if r == "n":
                        print("Winner is hidden.")
                        return
            i += 1

play()